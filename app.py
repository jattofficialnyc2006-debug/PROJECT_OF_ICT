import streamlit as st

# Page Configuration
st.set_page_config(page_title="Mechanical Converter", layout="centered")

# Custom CSS for Mechanical Background and Styling
st.markdown("""
    <style>
    .stApp {
        background-image: url("https://www.transparenttextures.com/patterns/carbon-fibre.png"), 
                          linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)),
                          url("https://images.unsplash.com/photo-1506422748170-33e7e5cd354c?q=80&w=2070");
        background-attachment: fixed;
        background-size: cover;
        color: #E0E0E0;
    }
    
    .main-header {
        font-family: 'Courier New', Courier, monospace;
        color: #FFD700;
        text-align: center;
        border-bottom: 2px solid #FFD700;
        padding-bottom: 10px;
    }
    
    .user-info {
        text-align: right;
        color: #FFA500;
        font-weight: bold;
        margin-top: -20px;
    }
    
    .stNumberInput, .stSelectbox, .stButton {
        background-color: rgba(50, 50, 50, 0.8);
        border: 1px solid #FFD700;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# Application Header
st.markdown('<h1 class="main-header">⚙️ Mechanical Unit & Density Tool</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="user-info">Developer: Muhammad Haider Jalil | Roll No: 25-ME-53</p>', unsafe_allow_html=True)

# Sidebar for Navigation
option = st.sidebar.selectbox("Select Function", ["Unit Converter", "Material Density Checker"])

if option == "Unit Converter":
    st.header("🔧 Mechanical Unit Converter")
    
    col1, col2 = st.columns(2)
    
    with col1:
        value = st.number_input("Enter Value", value=1.0)
        category = st.selectbox("Category", ["Length", "Pressure", "Force"])
    
    if category == "Length":
        units = ["Meters", "Inches", "Feet", "Millimeters"]
        from_u = st.selectbox("From", units)
        to_u = st.selectbox("To", units)
        
        # Conversion Logic (Simple example: relative to meters)
        m_factors = {"Meters": 1, "Inches": 0.0254, "Feet": 0.3048, "Millimeters": 0.001}
        result = value * (m_factors[from_u] / m_factors[to_u])
        st.success(f"**Result:** {result:.4f} {to_u}")

    elif category == "Pressure":
        units = ["Pascal", "Bar", "PSI", "Atm"]
        from_u = st.selectbox("From", units)
        to_u = st.selectbox("To", units)
        
        p_factors = {"Pascal": 1, "Bar": 100000, "PSI": 6894.76, "Atm": 101325}
        result = value * (p_factors[from_u] / p_factors[to_u])
        st.success(f"**Result:** {result:.4f} {to_u}")

elif option == "Material Density Checker":
    st.header("🔩 Material Density Checker")
    
    # Common engineering materials (kg/m^3)
    densities = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Brass": 8500,
        "Titanium": 4500,
        "Cast Iron": 7200
    }
    
    selected_material = st.selectbox("Select a Material", list(densities.keys()))
    density = densities[selected_material]
    
    st.info(f"The density of **{selected_material}** is approximately **{density} kg/m³**.")
    
    # Mass Calculator Feature
    st.subheader("Calculate Mass")
    volume = st.number_input("Enter Volume (m³)", value=1.0)
    mass = density * volume
    st.write(f"Total Mass: **{mass:,.2f} kg**")
