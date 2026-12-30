"""Take the pictures of the website and of the introduction film.

Usage (repository root, project .venv, Windows):

    python docs/videos/demo.py website docs/website/screenshots
    python docs/videos/demo.py intro dist/videos/work/intro/clips

The real windows run with the invented network of
``tools/build_manual_screenshots.py``, extended by Protect, Access, Drive and a
partly documented NetBox. Nothing is contacted: refresh and connection checks
are replaced, the configuration lives in a temporary folder and holds
placeholder tokens. The windows open beside the visible desktop without taking
the focus, so the user can go on working. Every text of a window is checked for
the name, folder and computer of the Windows user before it is captured.
"""

from __future__ import annotations

import copy
import ctypes
import os
import sys
import tempfile
import time
from ctypes import wintypes
from dataclasses import replace
from pathlib import Path

os.environ["QT_QPA_PLATFORM"] = "windows"
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import build_manual_screenshots as manual  # noqa: E402
from PySide6.QtCore import (  # noqa: E402
    QAbstractListModel,
    QEvent,
    QLocale,
    QModelIndex,
    QObject,
    QPoint,
    QRect,
    Qt,
)
from PySide6.QtGui import QColor, QImage, QPainter  # noqa: E402
from PySide6.QtWidgets import (  # noqa: E402
    QAbstractButton,
    QAbstractItemView,
    QApplication,
    QComboBox,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QSplitter,
    QTextEdit,
    QWidget,
)

from unifi2netbox import pipeline, theme  # noqa: E402
from unifi2netbox.config import (  # noqa: E402
    AccessConfig,
    BehaviorConfig,
    DriveConfig,
    NetBoxConfig,
    ProtectConfig,
    UiConfig,
    UniFiConfig,
    load_access_config,
    load_config,
    load_drive_config,
    load_protect_config,
    load_unifi_config,
    save_connections,
    save_ui_config,
)
from unifi2netbox.gui import MainWindow, SettingsDialog  # noqa: E402
from unifi2netbox.gui_backup import BackupDialog, RestoreDialog  # noqa: E402
from unifi2netbox.gui_manual import ManualWindow  # noqa: E402
from unifi2netbox.gui_review import ConfirmDialog, HistoryDialog  # noqa: E402
from unifi2netbox.gui_typepicker import DeviceTypePicker  # noqa: E402
from unifi2netbox.gui_typesync import SyncDialog  # noqa: E402
from unifi2netbox.inventory import (  # noqa: E402
    InventoryDevice,
    InventoryDeviceRole,
    InventoryDisk,
    InventoryPrefix,
    InventorySnapshot,
    InventorySource,
    InventoryVlan,
    InventoryVlanGroup,
)
from unifi2netbox.links import LLDP, InventoryLink  # noqa: E402
from unifi2netbox.netbox import ConnectionResult, ConnectionState  # noqa: E402
from unifi2netbox.netbox_backup import write_backup  # noqa: E402
from unifi2netbox.netbox_types import NetBoxType, NetBoxTypes, compare  # noqa: E402
from unifi2netbox.refresh import RefreshResult, RefreshStatus  # noqa: E402
from unifi2netbox.window_frame import install, native_handle  # noqa: E402

WIDTH, HEIGHT = 1440, 900
DOOR = "create:unifi_network:access:door"


# -- invented network ----------------------------------------------------------


def _device(key, name, serial, model, number, address="", firmware="", kind=""):
    return InventoryDevice(
        key,
        name,
        serial,
        model,
        "Ubiquiti",
        manual._mac(number),
        manual.SITE,
        kind,
        "ONLINE",
        address,
        firmware,
    )


NVR = ("Video Recorder", "DEMO0011", "UNVR", 11)
CAMERA = ("Camera Entrance", "DEMO0012", "G5 Bullet", 12)
UNAS = ("Storage", "DEMO0013", "UNAS Pro", 13)


def demo_refresh(*_args, **_kwargs) -> RefreshResult:
    """The network of the manual, with more sources and a grown NetBox."""
    unifi = manual.unifi_snapshot()
    door = next(d for d in unifi.devices if d.source_id == "door")
    unifi = replace(
        unifi,
        devices=tuple(d for d in unifi.devices if d is not door),
        links=(
            *unifi.links,
            InventoryLink("gw", 10, "core", 25, LLDP),
            InventoryLink("core", 1, "office", 1, LLDP),
            InventoryLink("ap2", None, "office", 2, LLDP),
        ),
    )
    protect = InventorySnapshot(
        InventorySource.UNIFI_PROTECT,
        manual.WHEN,
        source_version="7.3.74",
        devices=(
            _device("nvr", *NVR, "10.20.0.50", "6.0.11", "nvr"),
            _device("cam", *CAMERA, "10.20.30.51", "5.1.4", "camera"),
        ),
    )
    access = InventorySnapshot(
        InventorySource.UNIFI_ACCESS,
        manual.WHEN,
        devices=(replace(door, serial="", kind="intercom"),),
    )
    drive = InventorySnapshot(
        InventorySource.UNIFI_DRIVE,
        manual.WHEN,
        devices=(_device("unas", *UNAS, "10.20.0.60", "6.0.11", "unas"),),
        disks=tuple(
            InventoryDisk(
                "unas",
                str(slot),
                "EXAMPLE-8TB",
                f"DEMO-DISK-{slot}",
                "1.0",
                "HDD",
                8_000_000_000_000,
                "optimal",
                34,
                100,
                "Pool 1",
            )
            for slot in range(1, 5)
        ),
    )
    netbox = manual.netbox_snapshot()
    netbox = replace(
        netbox,
        devices=(
            *netbox.devices,
            _device("6", *NVR),
            _device("7", *CAMERA),
            _device("8", *UNAS),
        ),
        device_roles=(
            *netbox.device_roles,
            InventoryDeviceRole("24", "Door access"),
        ),
        vlan_groups=(
            InventoryVlanGroup(
                "51", f"UniFi {manual.SITE}", "unifi-example-lab", "dcim.site", "31"
            ),
        ),
        vlans=(
            InventoryVlan("61", 1, "Default", "51", "active"),
            InventoryVlan("62", 30, "Smart Home", "51", "active"),
        ),
        prefixes=(
            InventoryPrefix("71", "10.20.0.0/24", "61", "dcim.site", "31", "active"),
        ),
    )
    status = {"last_updated": manual.WHEN}
    return RefreshResult(
        netbox=RefreshStatus(snapshot=netbox, **status),
        unifi=RefreshStatus(snapshot=unifi, **status),
        protect=RefreshStatus(snapshot=protect, **status),
        access=RefreshStatus(snapshot=access, **status),
        drive=RefreshStatus(snapshot=drive, **status),
    )


def _online(version):
    def check(_config) -> ConnectionResult:
        return ConnectionResult(ConnectionState.ONLINE, "Demo data.", version)

    return check


CHECKERS = {
    "checker": _online("4.7.3"),
    "unifi_checker": _online("11.0.99"),
    "protect_checker": _online("7.3.74"),
    "access_checker": _online(""),
    "drive_checker": _online(""),
}


def write_config(path: Path, dark: bool) -> None:
    save_connections(
        path,
        NetBoxConfig(url="https://netbox.example.com", token="demo-token"),
        UniFiConfig(url="https://unifi.example.com", token="demo-key"),
        BehaviorConfig(
            default_device_role_name="Access Point", netbox_site_name=manual.SITE
        ),
        ProtectConfig(url="https://protect.example.com", token="demo-key"),
        AccessConfig(url="https://access.example.com:12445", token="demo-key"),
        DriveConfig(url="https://drive.example.com", token="demo-key"),
    )
    save_ui_config(path, UiConfig(theme="dark" if dark else "light"))


# -- capture -------------------------------------------------------------------


class _Info(ctypes.Structure):
    _fields_ = [
        ("size", wintypes.DWORD),
        ("width", wintypes.LONG),
        ("height", wintypes.LONG),
        ("planes", wintypes.WORD),
        ("bits", wintypes.WORD),
        ("rest", wintypes.DWORD * 6),
    ]


def _frame(hwnd) -> tuple[wintypes.RECT, wintypes.RECT]:
    """Outer rectangle and the visible one without the invisible border."""
    outer, visible = wintypes.RECT(), wintypes.RECT()
    ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(outer))
    ctypes.windll.dwmapi.DwmGetWindowAttribute(
        hwnd, 9, ctypes.byref(visible), ctypes.sizeof(visible)
    )
    return outer, visible


def grab(window: QWidget) -> QImage:
    """The window with its title bar, also when it is beside the desktop."""
    user, gdi = ctypes.windll.user32, ctypes.windll.gdi32
    for function in (user.GetDC, gdi.CreateCompatibleDC, gdi.CreateCompatibleBitmap):
        function.restype = wintypes.HANDLE
    hwnd = wintypes.HWND(native_handle(window))
    outer, visible = _frame(hwnd)
    width, height = outer.right - outer.left, outer.bottom - outer.top
    screen = wintypes.HANDLE(user.GetDC(None))
    target = wintypes.HANDLE(gdi.CreateCompatibleDC(screen))
    bitmap = wintypes.HANDLE(gdi.CreateCompatibleBitmap(screen, width, height))
    gdi.SelectObject(target, bitmap)
    user.PrintWindow(hwnd, target, 2)
    info = _Info(40, width, -height, 1, 32)
    data = ctypes.create_string_buffer(width * height * 4)
    gdi.GetDIBits(target, bitmap, 0, height, data, ctypes.byref(info), 0)
    gdi.DeleteObject(bitmap)
    gdi.DeleteDC(target)
    user.ReleaseDC(None, screen)
    image = QImage(data.raw, width, height, width * 4, QImage.Format.Format_RGB32)
    return image.copy(
        visible.left - outer.left,
        visible.top - outer.top,
        visible.right - visible.left,
        visible.bottom - visible.top,
    )


def _texts(window: QWidget):
    for widget in (window, *window.findChildren(QWidget)):
        if not widget.isVisible():
            continue
        yield widget.windowTitle()
        if isinstance(widget, (QLabel, QLineEdit, QAbstractButton)):
            yield widget.text()
        elif isinstance(widget, QComboBox):
            yield widget.currentText()
        elif isinstance(widget, (QTextEdit, QPlainTextEdit)):
            yield widget.toPlainText()
        elif isinstance(widget, QAbstractItemView) and widget.model():
            yield from _cells(widget.model(), QModelIndex())


def _cells(model, parent):
    flat = isinstance(model, QAbstractListModel)
    for row in range(model.rowCount(parent)):
        for column in range(1 if flat else model.columnCount(parent)):
            yield str(model.index(row, column, parent).data() or "")
        if not flat:
            yield from _cells(model, model.index(row, 0, parent))


class Quiet(QObject):
    """Opens every window beside the desktop and without the focus."""

    def eventFilter(self, watched, event) -> bool:  # noqa: N802
        if (
            event.type() == QEvent.Type.Polish
            and isinstance(watched, QWidget)
            and watched.isWindow()
        ):
            watched.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
            watched.move(
                QApplication.primaryScreen().virtualGeometry().right() + 200, 0
            )
        return False


class Recorder(manual.Shooter):
    def __init__(self, app, out: Path, folder: Path, dark: bool, clips: bool) -> None:
        super().__init__(app, out, folder)
        self.clips, self.points = clips, {}
        write_config(self.path, dark)
        self.main = MainWindow(self.path, self.pool, open_first_run=False, **CHECKERS)
        self.main.show()
        # More room for the values than the program gives them at first.
        self.main.findChild(QSplitter).setSizes([790, 610])
        self.origin = {}

    def wait(self, ready) -> None:
        for _ in range(600):
            self.app.processEvents()
            if ready():
                return
            time.sleep(0.01)
        raise SystemExit("Timeout while waiting for a window")

    def fit(self, window: QWidget) -> None:
        """Give the visible frame, including the title bar, the picture size."""
        window.resize(WIDTH, HEIGHT)
        self.app.processEvents()
        _, box = _frame(wintypes.HWND(native_handle(window)))
        window.resize(
            2 * WIDTH - (box.right - box.left), 2 * HEIGHT - (box.bottom - box.top)
        )
        self.settle()

    def still(self, name: str, window: QWidget, dialog: QWidget | None = None) -> None:
        """Capture a window, or a dialog in the middle of the window behind it."""
        names = [os.environ["USERNAME"], os.environ["COMPUTERNAME"], str(Path.home())]
        pictures = []
        for widget in filter(None, (window, dialog)):
            self.settle()
            self.app.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
            self.scrub(widget)
            time.sleep(0.15)
            self.app.processEvents()
            for text in _texts(widget):
                if any(item.lower() in text.lower() for item in names):
                    raise SystemExit(f"{name}: the window shows a private name or path")
            pictures.append(grab(widget))
        picture = pictures[0]
        self.origin = {window: QPoint(0, 0)}
        if dialog is not None:
            box = pictures[1].rect()
            box.moveCenter(picture.rect().center())
            self.origin[dialog] = box.topLeft()
            painter = QPainter(picture)
            painter.drawImage(box, pictures[1])
            painter.setPen(QColor("#5b6270"))
            painter.drawRect(box.adjusted(-1, -1, 0, 0))
            painter.end()
        if self.clips:
            folder = self.out / name
            folder.mkdir(parents=True, exist_ok=True)
            picture.save(str(folder / "0000.png"))
            (folder / "meta.txt").write_text("0.000;-1;-1;0\n", encoding="utf-8")
        else:
            picture.save(str(self.out / f"{name}.png"))
        print("wrote", name, picture.width(), picture.height())

    def point(self, key: str, widget: QWidget, area: QRect | None = None) -> None:
        """Place of a widget, or of an area in it, in the last picture."""
        window = widget.window()
        _, box = _frame(wintypes.HWND(native_handle(window)))
        area = area or widget.rect()
        place = widget.mapToGlobal(area.topLeft()) - QPoint(box.left, box.top)
        place += self.origin.get(window, QPoint(0, 0))
        self.points[key] = (place.x(), place.y(), area.width(), area.height())

    def write_points(self) -> None:
        lines = [";".join(map(str, (key, *p))) for key, p in self.points.items()]
        (self.out / "points.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # -- views -----------------------------------------------------------------

    def refresh(self) -> None:
        self.main.recheck()
        self.settle(self.main)
        self.main.refresh_inventory_preview()
        self.settle(self.main)

    def show(self, category: str, device: str = "") -> None:
        self.main.set_filter(category)
        self.settle(self.main)
        if device:
            self.select_device(self.main, device)
        elif category == "networks":
            self.main.network_table.selectRow(1)
            self.settle(self.main)

    def settings(self, page: str) -> SettingsDialog:
        dialog = SettingsDialog(
            self.path,
            load_config(self.path),
            self.pool,
            parent=self.main,
            unifi_config=load_unifi_config(self.path),
            protect_config=load_protect_config(self.path),
            access_config=load_access_config(self.path),
            drive_config=load_drive_config(self.path),
            **CHECKERS,
        )
        dialog.show()
        dialog.show_page(page)
        return dialog

    def candidates(self):
        self.show("create", "Door Intercom")
        return self.main.type_candidates()

    def picker(self) -> DeviceTypePicker:
        found, note = self.candidates()
        picker = DeviceTypePicker(
            found,
            hint="UA Intercom",
            hint_manufacturer="Ubiquiti",
            note=note,
            refresh_library=lambda: [],
            pool=self.pool,
            parent=self.main,
        )
        picker.resize(980, 660)
        picker.show()
        return picker

    def editor(self):
        """The editor with a definition whose NetBox type has other values."""
        found, _note = self.candidates()
        self.local = next(c for c in found if c.source == "local")
        self.main.type_catalog = lambda: manual.DEMO_CATALOG
        self.main.create_netbox_object = lambda *args: None
        self.main.netbox_device_types = lambda: NetBoxTypes()
        editor = self.main.show_type_editor()
        self.fit(editor)
        editor.open_path(Path(self.local.path))
        self.wait(lambda: editor.catalog.loaded and not editor.catalog_runner.busy)
        editor.set_catalog(manual.DEMO_CATALOG)
        editor.run_validation()
        document = copy.deepcopy(editor.doc)
        document["weight"], document["weight_unit"] = 1, "kg"
        document["interfaces"][0]["poe_type"] = "type1-ieee802.3af"
        self.types = NetBoxTypes((NetBoxType("12", document, 1),), loaded=True)
        editor._types_finished(self.types)
        self.wait(lambda: editor.statuses and not editor.status_runner.busy)
        editor._paint_tree()
        view = editor.table_view
        for fold in ("comments", "netbox"):
            view.folds[fold].set_collapsed(True)
        view.tabs.setCurrentWidget(view.sections["interfaces"])
        view.splitter.setSizes([200, 30, 30, 420])
        # Again, because the folded sections make the window smaller.
        self.settle()
        self.fit(editor)
        return editor

    def sync(self, editor) -> SyncDialog:
        dialog = SyncDialog(
            editor.doc,
            compare(editor.doc, self.types),
            self.types,
            None,
            self.pool,
            parent=editor,
        )
        for field in ("weight", "weight_unit"):
            dialog.set_choice(f"field:{field}", "netbox")
        dialog.show()
        return dialog

    def choose_type(self) -> None:
        """The intercom gets the local type and a role of its own."""
        self.main.set_device_type_choice(DOOR, self.local)
        self.main.review.set_choice("role", DOOR, "Door access")
        self.main.on_detail_changed()
        self.settle(self.main)

    def confirm(self) -> ConfirmDialog:
        review = self.main.review
        dialog = ConfirmDialog(
            review,
            review.plan,
            dry_run=False,
            network_plan=review.network_plan,
            interface_plan=review.interface_plan,
            cable_plan=review.cable_plan,
            disk_plan=review.disk_plan,
            custom_field_plan=review.custom_field_plan,
            mgmt_ip_plan=review.mgmt_ip_plan,
            sfp_plan=review.sfp_plan,
            site_detail_plan=review.site_detail_plan,
            type_import_plan=review.type_import_plan(),
        )
        dialog.show()
        return dialog

    def history(self) -> HistoryDialog:
        dialog = HistoryDialog(manual.demo_runs(), self.main)
        dialog.resize(1160, 560)
        dialog.show()
        return dialog

    def backup(self) -> BackupDialog:
        dialog = BackupDialog(
            self.main.netbox.config, self.pool, self.main, folder=self.folder
        )
        dialog.resize(760, 400)
        dialog.path_edit.setText("netbox-backup-netbox.example.com-2026-11-20.json")
        dialog.show()
        return dialog

    def restore(self) -> RestoreDialog:
        file = self.folder / "netbox-backup-netbox.example.com-2026-11-20.json"
        write_backup(manual.demo_backup(), file)
        dialog = RestoreDialog(
            self.main.netbox.config,
            self.pool,
            self.main,
            backend_factory=lambda config: manual.EmptyTarget(),
        )
        dialog.resize(940, 760)
        dialog.load(file)
        dialog.file_edit.setText(file.name)
        dialog.url.setText("https://netbox-test.example.com")
        dialog.show()
        dialog.check()
        self.wait(dialog.restore_button.isEnabled)
        return dialog

    # -- picture sets ----------------------------------------------------------

    def website(self) -> None:
        self.refresh()
        self.fit(self.main)
        editor = self.editor()
        self.still("types", editor)
        editor.close()
        self.choose_type()
        self.show("all", "Core Switch")
        self.still("review", self.main)
        self.show("interfaces")
        self.still("interfaces", self.main)
        self.show("cables")
        self.still("cables", self.main)
        self.show("all", "Core Switch")
        dialog = self.confirm()
        self.still("confirm", self.main, dialog)
        dialog.close()
        dialog = self.restore()
        self.still("restore", self.main, dialog)
        dialog.close()

    def dark(self) -> None:
        self.refresh()
        self.fit(self.main)
        self.editor().close()
        self.choose_type()
        self.show("networks")
        self.still("dark", self.main)

    def intro(self) -> None:
        self.fit(self.main)
        self.main.recheck()
        self.settle(self.main)
        self.still("connected", self.main)
        self.point("refresh", self.main.refresh_button)
        dialog = self.settings("UniFi Network")
        self.still("settings", self.main, dialog)
        dialog.close()
        self.refresh()
        self.show("all", "Core Switch")
        self.still("review", self.main)
        cards = list(self.main.cards.values())
        area = QRect(cards[0].geometry().topLeft(), cards[-1].geometry().bottomRight())
        self.point("cards", cards[0].parentWidget(), area)
        for name, button in self.main.segments.items():
            self.point(f"f-{name}", button)
        self.point("types", self.main.types_button)
        self.point("manual", self.main.manual_button)
        picker = self.picker()
        self.still("new", self.main)
        self.still("picker", self.main, picker)
        picker.close()
        editor = self.editor()
        self.still("editor", editor)
        dialog = self.sync(editor)
        self.still("sync", editor, dialog)
        dialog.close()
        editor.close()
        self.choose_type()
        for name in (
            "networks",
            "interfaces",
            "cables",
            "addresses",
            "wireless",
            "modules",
        ):
            self.show(name)
            self.still(name, self.main)
        self.show("all", "Storage")
        self.still("storage", self.main)
        self.show("all", "Core Switch")
        self.still("ready", self.main)
        self.point("dry-run", self.main.dry_run_only)
        self.point("apply", self.main.execute_plan_button)
        dialog = self.confirm()
        self.still("confirm", self.main, dialog)
        dialog.close()
        dialog = self.history()
        self.still("history", self.main, dialog)
        dialog.close()
        dialog = self.backup()
        self.still("backup", self.main, dialog)
        dialog.close()
        dialog = self.restore()
        self.still("restore", self.main, dialog)
        dialog.close()
        for language in ("de", "en"):
            window = ManualWindow(self.main, language=language)
            window.show()
            window.show_page("05-applying/02-write-order-and-safeguards.md")
            self.fit(window)
            self.still(f"manual-{language}", window)
            window.close()
        self.write_points()


def main() -> None:
    kind, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    pipeline.refresh_snapshots = demo_refresh
    QLocale.setDefault(QLocale("en_GB"))
    app = QApplication([sys.argv[0]])
    app.setApplicationName("unifi2netbox")
    install(app)
    quiet = Quiet(app)
    app.installEventFilter(quiet)
    for step in {"website": ("website", "dark"), "intro": ("intro",)}[kind]:
        dark = step != "website"
        # As on a computer whose Windows uses the same mode as the program.
        scheme = Qt.ColorScheme.Dark if dark else Qt.ColorScheme.Light
        app.styleHints().setColorScheme(scheme)
        theme.apply_theme(app, dark)
        with tempfile.TemporaryDirectory() as folder:
            recorder = Recorder(app, out, Path(folder), dark, kind == "intro")
            getattr(recorder, step)()
            recorder.main.close()
            recorder.settle()


if __name__ == "__main__":
    main()
