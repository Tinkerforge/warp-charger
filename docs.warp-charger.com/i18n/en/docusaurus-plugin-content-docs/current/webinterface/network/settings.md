---
sidebar_position: 1
---

# Settings

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


<Screenshot id="network/settings" alt="Network settings" />

This page allows configuring the *hostname* of the [WARP Charger](@current-charger/introduction) or [WARP Energy Manager](@current-wem/introduction) for all
connected networks. Additionally, *mDNS* can be enabled or disabled. Via mDNS, other devices on the network can find the WARP Charger or WARP Energy Manager.
This simplifies, for example, the setup of a charge management cluster. [EEBUS](/webinterface/interfaces/eebus.md) requires mDNS to be enabled.

The **Transport mode** setting controls whether the web interface is accessible via HTTP (insecure), HTTPS (secure), or both at the same time. The respective *port* can be configured (default is port 80 for HTTP and 443 for HTTPS). For HTTPS, a custom *certificate* in PEM or DER format and the corresponding *private key* can be provided. If no certificate is provided, an internal self-signed certificate is used. Custom certificates and keys can be uploaded via the [TLS Certificates](/webinterface/system/tls-certificates.md) page.
