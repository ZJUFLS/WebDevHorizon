Add a new Omron NJ/NX EtherNet/IP device type that users can create and operate. Its connection should be configured with a host or host:port address, defaulting to port 44818 when the port is omitted, and symbolic tags should be defined with the same tag editor already used for EtherNet/IP devices. At runtime those tags need to be polled and writable, with connection status reported.

Ship this driver as an optional plugin: when its package isn't installed, the Omron NJ/NX device type should simply be unavailable and FUXA should still start normally.
