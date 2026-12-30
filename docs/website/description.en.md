## Does your documentation still match the network?

A new access point, a switch moved to another port, a changed VLAN: done in a minute in UniFi, and often forgotten in NetBox. unifi2netbox reads the inventory from UniFi, compares it with NetBox and shows you every difference. You decide what is applied. UniFi is only read, and NetBox changes only after you confirm.

## What the program can do

**Comparing devices**

- **Matching:** Finds the NetBox device for each UniFi device, first by name, then by serial number, then by MAC address. Ambiguous matches are reported as a conflict instead of guessed.
- **New devices:** Creates them with device type, role, site and status. A device type that clearly fits is already suggested.
- **Changed devices:** Shows the values from UniFi and NetBox side by side. You select name, serial number, site and firmware one by one.
- **Firmware and management IP:** Writes the firmware to the custom field `firmware` and the management address as primary IPv4.
- **Only in NetBox:** Lists devices that UniFi no longer reports. Deciding and deleting is up to you.

**Networks, ports and cables**

- **Networks:** VLANs in a VLAN group of their own for the site, with the matching prefixes.
- **Interfaces:** Mode, VLANs, description, fixed speed and PoE of the switch ports on the matching NetBox interfaces.
- **Cables:** Suggests cables from uplink and LLDP data. Links that are confirmed twice are already checked.
- **Addresses:** DHCP pools as IP ranges and fixed client addresses as reserved IP addresses.
- **Wireless:** Wireless LANs with status, authentication and VLAN, without reading the passphrase.
- **Modules:** Plugged SFP modules as inventory items of the device.

**More than UniFi Network**

- **UniFi Protect:** Recorders and cameras.
- **UniFi Access:** Hubs, readers and intercoms.
- **UniFi Drive:** A UNAS with its drives.

**Device types**

- **Search:** In NetBox, in your local folder and in the devicetype-library of the NetBox community.
- **Editor:** Edit and validate device types as a table or as YAML, with data from techspecs.ui.com if you like.
- **Import:** If NetBox lacks the type you chose, it is created as a separate, visible step.
- **Sync with NetBox:** Compares your definitions with NetBox and transfers values in both directions, one by one or all at once.

**Writing safely**

- **Dry run:** Checks everything and writes nothing.
- **Before writing**, the program reads UniFi and NetBox again. Anything that changed since the preview is skipped.
- **After writing**, it reads every value back and marks it as verified or as a mismatch.
- **Write history:** Keeps every run with its results.

**NetBox backup and restore**

- **Backup:** Saves the data of NetBox to a JSON or YAML file, with images if you like.
- **Restore:** Writes a backup to the same or another NetBox, after a check with a dry run. You can create only what is missing, update what differs, or empty NetBox first. Before emptying it, the program backs up the target and asks you to type the name of the server.

**Also included**

- **Connections at a glance:** The header shows whether each service can be reached.
- **Built-in manual** with F1, in English and German, with full-text search. Light and dark mode.
- **Export:** The raw data from UniFi can be saved for troubleshooting.

## Getting started

You need **NetBox 4.7** with an API token and **UniFi Network** with a local API key. Port configuration, SFP modules, wireless LANs and DHCP data need UniFi Network 11.0. Read permission in NetBox is enough to look around.

**Windows 11**

1. Download the setup and run it. No administrator rights are needed, and Python is included.
2. The setup is not signed, so Windows may warn about an unknown publisher. Compare the checksum with `SHA256SUMS.txt` on GitHub, then choose **More info** and **Run anyway**.

**Ubuntu (x64)**

1. Download the `.deb` package and install it with `sudo apt install ./unifi2netbox_<version>_amd64.deb`.
2. Start the program from the application menu or with `unifi2netbox`.

For other Linux systems there is an archive: unpack `unifi2netbox-<version>-linux-x86_64.tar.gz` and start `unifi2netbox/unifi2netbox` in it.

**After that**

1. Enter the addresses and keys under **Settings**, and choose the NetBox site and the default role.
2. Click **Refresh**. This only reads.
3. Look at the differences, make your selection, and try it with **Dry run** before you write with **Apply**.

Install a newer version over the old one. Your settings are kept.

## Data and network

- Settings, the last inventories and the write history are stored on your computer: in `%LOCALAPPDATA%\unifi2netbox` on Windows and in `~/.config/unifi2netbox` on Linux. Uninstalling keeps the folder.
- API keys and tokens are stored there **in plain text**. Protect the folder and use keys with as few permissions as possible.
- The program talks to your NetBox and your UniFi consoles. Certificates are verified, and you can use a certificate authority of your own.
- It uses the internet only when you click: GitHub for the devicetype-library and techspecs.ui.com for product data. At most a model or file name is sent. Both can be switched off.
- Backups are stored where you save them. They contain the data of your network, but no users, tokens, permissions or secrets.

## Limits

- The interface is in English only; the manual is available in English and German.
- The comparison works in one direction only, from UniFi to NetBox. The program changes nothing in UniFi.
- The comparison is made for one UniFi installation and one site.
- The comparison never deletes anything. Something is deleted only when you explicitly choose it: a single template when syncing a device type, or objects during a restore.
- It does not create sites or roles, except during a restore. Port bundles (LAG) are only shown.
- The Linux packages are built automatically and tested without a display. They have not been checked on a real Linux desktop yet.
