import streamlit as st
import pdfplumber
import re
import json

# ====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Mimosa Link Budget Dashboard",
    layout="wide"
)

# =====================================================
# LOGIN PAGE
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🔐 Login | Mimosa Config Tool")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    login_btn = st.button("Login")

    if login_btn:

        if username == "admin" and password == "mimosa@12345":
            st.session_state.logged_in = True
            st.rerun()

        else:
            st.error("Invalid Username or Password")

    st.stop()

# =====================================================
# MAIN APPLICATION
# =====================================================

st.title("📡 Mimosa Config Tool")

uploaded_file = st.file_uploader(
    "Upload Mimosa Link Budget PDF",
    type=["pdf"]
)

if uploaded_file:
    st.success("PDF Uploaded Successfully")





# =====================================================
# PDF EXTRACTION
# =====================================================

def extract_pdf_text(pdf_file):

    full_text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page_num, page in enumerate(pdf.pages, start=1):

            page_text = page.extract_text()

            if page_text:

                full_text += f"\n\n===== PAGE {page_num} =====\n\n"
                full_text += page_text

    return full_text


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def clean_text(value):

    if not value:
        return ""

    value = value.replace("\n", " ")
    value = re.sub(r"\s+", " ", value)

    return value.strip()


def get_value(pattern, text):

    try:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return clean_text(match.group(1))

    except:
        pass

    return ""


# =====================================================
# SITE A
# =====================================================

def extract_site_a(text):

    site = {}

    block = ""

    match = re.search(
        r"Site A(.*?)Site B",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        block = match.group(1)

    site["Name"] = get_value(
        r"Site Name\s*(.*?)\s*Location",
        block
    )

    site["Location"] = get_value(
        r"Location\s*([0-9\.\-]+/[0-9\.\-]+)",
        block
    )

    site["Elevation"] = get_value(
        r"Elevation\s*(\d+)m",
        block
    )

    site["Height"] = get_value(
        r"Height\s*(\d+)m",
        block
    )

    site["Tilt"] = get_value(
        r"Tilt\s*([-\d\.]+)",
        block
    )

    site["Heading"] = get_value(
        r"Heading\s*([\d\.]+)",
        block
    )

    return site


# =====================================================
# SITE B
# =====================================================

def extract_site_b(text):

    site = {}

    block = ""

    match = re.search(
        r"Site B(.*?)Radio A",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        block = match.group(1)

    site["Name"] = get_value(
        r"Site Name\s*(.*?)\s*Location",
        block
    )

    site["Location"] = get_value(
        r"Location\s*([0-9\.\-]+/[0-9\.\-]+)",
        block
    )

    site["Elevation"] = get_value(
        r"Elevation\s*(\d+)m",
        block
    )

    site["Height"] = get_value(
        r"Height\s*(\d+)m",
        block
    )

    site["Tilt"] = get_value(
        r"Tilt\s*([-\d\.]+)",
        block
    )

    site["Heading"] = get_value(
        r"Heading\s*([\d\.]+)",
        block
    )

    return site


# =====================================================
# MAIN
# =====================================================

if uploaded_file:

    full_text = extract_pdf_text(uploaded_file)
    site_a = extract_site_a(full_text)
    site_b = extract_site_b(full_text)

    # -----------------------------------------------
    # LINK SETTINGS
    # -----------------------------------------------

    link = {}

    link["Channel Width"] = get_value(
        r"Channel Width\s*(.*?)\s*Center Frequency",
        full_text
    )

    link["Frequency"] = get_value(
        r"Center Frequency 1\s*(\d+)",
        full_text
    )

    link["Power"] = get_value(
        r"Power 1\s*(\d+)",
        full_text
    )

    link["Polarization"] = get_value(
        r"Polarization\s*(.*?)\s*Ground Level",
        full_text
    )

    link["Target SNR"] = get_value(
        r"Target SNR\s*(\d+)",
        full_text
    )

    link["Noise Figure"] = get_value(
        r"Noise Figure\s*(\d+)",
        full_text
    )

    # -----------------------------------------------
    # LINK STATS
    # -----------------------------------------------

    stats = {}

    stats["Distance"] = get_value(
        r"Link Distance\s*([\d\.]+)",
        full_text
    )

    stats["Reliability"] = get_value(
        r"Rain Reliability\s*([\d\.]+)",
        full_text
    )

    stats["Noise Floor"] = get_value(
        r"Noise Floor\s*(-?[\d\.]+)",
        full_text
    )

    stats["Rain Fade"] = get_value(
        r"Rain Fade\s*([\d\.]+)",
        full_text
    )

    stats["Path Loss"] = get_value(
        r"Free Space Path Loss\s*([\d\.]+)",
        full_text
    )

    stats["Atmospheric"] = get_value(
        r"Atmospheric Attenuation\s*([\d\.]+)",
        full_text
    )

    stats["Interference"] = get_value(
        r"Interference Loss\s*([\d\.]+)",
        full_text
    )

    stats["Fresnel"] = get_value(
        r"Fresnel Obstruction\s*([\d\.]+)",
        full_text
    )

    # -----------------------------------------------
    # RADIO
    # -----------------------------------------------

    radio = {}

    radio["Device"] = get_value(
        r"Radio Type\s*([A-Za-z0-9\-_]+)",
        full_text
    )

    radio["SSID"] = get_value(
        r"Radio Name\s*([A-Za-z0-9\-_\.]+)",
        full_text
    )

    radio["TX Power"] = get_value(
        r"Transmitter Power\s*\+\s*(\d+)",
        full_text
    )

    radio["Antenna Gain"] = get_value(
        r"Antenna Gain\s*\+\s*(\d+)",
        full_text
    )

    radio["Cable Loss"] = get_value(
        r"Mismatch/Cable Loss\s*(\d+)",
        full_text
    )

    # -----------------------------------------------
    # PERFORMANCE
    # -----------------------------------------------

    perf = {}

    perf["SNR"] = get_value(
        r"SNR\s*([\d\.]+)",
        full_text
    )

    perf["RSSI"] = get_value(
        r"RSSI\s*(-?[\d\.]+)",
        full_text
    )

    perf["PHY"] = get_value(
        r"PHY\s*(\d+)",
        full_text
    )

    perf["AGGR IP"] = get_value(
        r"AGGR IP\s*(\d+)",
        full_text
    )

    # =====================================================
    # JSON EXPORT
    # =====================================================

    export_data = {
        "AP": site_a,
        "SM": site_b,
        "Radio": radio,
        "Link_Settings": link,
        "Link_Statistics": stats,
        "Performance": perf
    }

    

    json_data = json.dumps(
        export_data,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="📥 Link Budget Summary",
        data=json_data,
        file_name="mimosa_link_budget.json",
        mime="application/json"
    )

    # =====================================================
    # SIDEBAR CONFIGURATION
    # =====================================================

    st.sidebar.header("⚙️ Device Configuration")

    vlan_id = st.sidebar.text_input(
    "Management VLAN ID",
    value="1370"
    )

    ap_ip = st.sidebar.text_input(
    "AP Management IP",
    value="10.209.96.66"
    )

    sm_ip = st.sidebar.text_input(
    "SM Management IP",
    value="10.209.96.67"
    )


    prefix_length = st.sidebar.number_input(
    "Prefix Length",
    min_value=1,
    max_value=32,
    value=29
    )

    gateway = st.sidebar.text_input(
    "Default Gateway",
    value="10.209.96.65"
    )
    

        
    # =====================================================
    # GET GPS COORDINATES
    # =====================================================

    ap_latitude = ""
    ap_longitude = ""

    sm_latitude = ""
    sm_longitude = ""

    try:
        if site_a.get("Location"):
            ap_parts = site_a["Location"].split("/")
            if len(ap_parts) == 2:
                ap_latitude = ap_parts[0].strip()
                ap_longitude = ap_parts[1].strip()
    except:
        pass

    try:
        if site_b.get("Location"):
            sm_parts = site_b["Location"].split("/")
            if len(sm_parts) == 2:
                sm_latitude = sm_parts[0].strip()
                sm_longitude = sm_parts[1].strip()
    except:
        pass

    ap_config = {
        "config-data": {

            "ietf-interfaces:interfaces": {
                "interface": [
                    {
                        "name": radio.get("SSID", ""),
                        "enabled": True,
                        "mimosa-wifi-ssid:config": {
                            "security-type": "mimosa-wifi-types:ssid-security-mode-wpa2-shared-key",
                            "shared-key": "dialog_5.2mimosa"
                        }
                    },

                    {
                        "name": f"vlan{vlan_id}",
                        "type": "iana-if-type:bridge",
                        "enabled": True,
                        "ietf-ip:ipv4": {
                            "enabled": True,
                            "address": [
                                {
                                    "ip": ap_ip,
                                    "prefix-length": prefix_length
                                }
                            ]
                        }
                    },

                    {
                        "mimosa-wifi-radio:access-point-configuration": {
                            "channel-configuration": {
                                "auto-channel": {
                                    "enabled": False
                                },
                                "channel": {
                                    
                                    "bandwidth": (
                                str(link.get("Channel Width", ""))
                                .replace("1 x ", "")
                                .replace(" MHz", "")
                                .strip()
                                
                                ),





                                    "frequency": int(
                                        link.get("Frequency", "0") or 0
                                    )
                                }
                            },
                            "power-configuration": {
                                "auto-power": {
                                    "enabled": False
                                },
                                "manual-power": {
                                    "transmit-power": int(
                                        radio.get("TX Power", "18") or 18
                                    )
                                },
                                "antenna-gain": int(
                                    radio.get("Antenna Gain", "25") or 25
                                )
                            }
                        }
                    }
                ]
            },

            "ietf-routing:routing": {
                "control-plane-protocols": {
                    "control-plane-protocol": [
                        {
                            "type": "static",
                            "name": "static",
                            "static-routes": {
                                "ietf-ipv4-unicast-routing:ipv4": {
                                    "route": [
                                        {
                                            "destination-prefix": "0.0.0.0/0",
                                            "next-hop": {
                                                "next-hop-address": gateway
                                            }
                                        }
                                    ]
                                }
                            }
                        }
                    ]
                }
            },

    "ietf-system:system": {
    "hostname": site_a.get("Name", ""),
    "clock": {
        "timezone-name": "Asia/Colombo"
    }
    },

    "mimosa-vlan:vlan": {
    "enabled": True,
    "management-vlan": {
        "enabled": True,
        "management-vlan-id": int(vlan_id)
    },
    "data-vlan": {
        "client-vlan-protocol-id": "vlan",
        "allow-all-tagged": True,
        "allow-untagged": False,
        "allow-management-traffic-uplink-to-ap": True
    },
    "default-client-configuration": {
        "enabled": True,
        "management-vlan": {
            "enabled": True,
            "management-vlan-id": int(vlan_id)
        }
    }
    },

    "mimosa-device:device": {
    "config": {},
    "mimosa-management-platform": {},
    "location": {
        "local": {
            "latitude": ap_latitude,
            "longitude": ap_longitude
        },
        "remote": {
            "latitude": sm_latitude,
            "longitude": sm_longitude
        }
    }
    },

    "mimosa:mimosa-json": {
    "WirelessLinkConfig": {
        "WirelessMode": "AccessPoint"
    }
    },

    "mimosa-wifi:wireless-link-configuration": {
    "device-mode": "access-point",
    "link-mode": "point-to-point"
    }
        }
    }
    
    sm_config = {
    "config-data": {

        "ietf-interfaces:interfaces": {
            "interface": [
                {
                    "name": f"vlan{vlan_id}",
                    "type": "iana-if-type:bridge",
                    "enabled": True,
                    "ietf-ip:ipv4": {
                        "enabled": True,
                        "address": [
                            {
                                "ip": sm_ip,
                                "prefix-length": prefix_length
                            }
                        ]
                    }
                }
            ]
        },

        "ietf-system:system": {
            "hostname": site_b.get("Name", ""),
            "clock": {
                "timezone-name": "Asia/Colombo"
            }
        },

    
            "mimosa-vlan:vlan": {
                "enabled": True,
                "management-vlan": {
                    "enabled": True,
                    "management-vlan-id": int(vlan_id)
                },
                "data-vlan": {
                    "client-vlan-protocol-id": "vlan",
                    "allow-all-tagged": True,
                    "allow-untagged": False,
                    "allow-management-traffic-uplink-to-ap": True
                },
                "default-client-configuration": {
                    "enabled": True,
                    "management-vlan": {
                        "enabled": True,
                        "management-vlan-id": int(vlan_id)
                    }
                }
            },
    
            "mimosa-device:device": {
                "config": {},
                "mimosa-management-platform": {},
                "location": {
                    "local": {
                        "latitude": sm_latitude,
                        "longitude": sm_longitude
                    },
                    "remote": {
                        "latitude": ap_latitude,
                        "longitude": ap_longitude
                    }
                }
            },
    
            "mimosa:mimosa-json": {
                "WirelessLinkConfig": {
                    "WirelessMode": "Subscriber"
                }
            },
    
            "mimosa-wifi:wireless-link-configuration": {
                "device-mode": "subscriber-module",
                "link-mode": "point-to-point"
            }
        }
            }
    

    col_ap, col_sm = st.columns(2)

    with col_ap:
            st.download_button(
        label="⬇️ AP Config",
        data=json.dumps(ap_config, indent=4),
        file_name=f"{site_a.get('Name', 'AP')}_AP_Config.json",
        mime="application/json"
    )

    with col_sm:
        st.download_button(
        label="⬇️ SM Config",
        data=json.dumps(sm_config, indent=4),
        file_name=f"{site_b.get('Name', 'SM')}_SM_Config.json",
        mime="application/json"
    )
    # =====================================================
    # DASHBOARD
    # =====================================================

    st.subheader("🌐 Link Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Distance", stats["Distance"])
    c2.metric("Frequency", link["Frequency"])
    c3.metric("SNR", perf["SNR"])
    c4.metric("RSSI", perf["RSSI"])

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📡 AP")
        st.json(site_a)

    with col2:
        st.subheader("📡 SM")
        st.json(site_b)

    st.divider()

    st.subheader("📡 Radio Information")
    st.json(radio)

    st.subheader("⚙️ Link Settings")
    st.json(link)

    st.subheader("📈 Link Statistics")
    st.json(stats)

    st.subheader("🚀 Performance")
    st.json(perf)
 
        

else:
    st.info("CFSS Tech Expert @2026")