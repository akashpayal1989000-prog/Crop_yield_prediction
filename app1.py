import streamlit as st
import joblib
import pandas as pd

import streamlit as st


crops = ['Rice', 'Pearl Millet', 'Chickpea', 'Groundnut', 'Sugarcane']
seasons = ['Winter', 'Summer', 'Rainy', 'Autumn']


models = {}
for c in crops:
    for s in seasons:
        model_path = f"{s.lower()}_{c.lower()}_rf_model.joblib"
        models[(c, s)] = joblib.load(model_path)

weather_vars = [
    'WINDSPEED (Meter per second)',
    'ACTUAL EVAPOTRANSPIRATION (Millimeters)',
    'PERCIPITATION (Millimeters)',
    'MAXIMUM TEMPERATURE (Centigrate)',
    'MINIMUM TEMPERATURE (Centigrate)'
]

crop_area_cols = {
    'Rice': 'RICE AREA (1000 ha)',
    'Pearl Millet': 'PEARL MILLET AREA (1000 ha)',
    'Chickpea': 'CHICKPEA AREA (1000 ha)',
    'Groundnut': 'GROUNDNUT AREA (1000 ha)',
    'Sugarcane': 'SUGARCANE AREA (1000 ha)',
}

fertilizer_irrigation = ['Nitrogen', 'Phosphate', 'Potash', 'Irrigated area']


features_per_crop_season = {}


for crop in crops:
    area_col = crop_area_cols[crop]
    for season in seasons:
        season_proper = season.capitalize()  # 'Winter', 'Summer', 'Rainy', 'Autumn'
        weather_features = [
            f"{season_proper} JAN-FEB {var}" if season == 'Winter' else
            f"{season_proper} MAR-MAY {var}" if season == 'Summer' else
            f"{season_proper} JUN-SEP {var}" if season == 'Rainy' else
            f"{season_proper} OCT-DEC {var}" for var in weather_vars
        ]

        features_list = ['Dist_Code_Num', area_col] + fertilizer_irrigation + weather_features

        features_per_crop_season[(crop, season)] = features_list


df_mapping = pd.read_csv('state_district_mapping.csv')


st.title("Seasonal Crop Yield Prediction")


crop = st.selectbox("Select Crop:", crops)
season = st.selectbox("Select Season:", seasons)


state = st.selectbox("State:", df_mapping['State Name'].unique())


districts_in_state = df_mapping[df_mapping['State Name'] == state]['Dist Name'].unique()
district = st.selectbox("District:", districts_in_state)


dist_code_num = df_mapping[
    (df_mapping['State Name'] == state) & 
    (df_mapping['Dist Name'] == district)]['Dist_Code_Num'].iloc[0]


always_zero_yield_districts_dict = {
    'Rice': ['Agar Malwa', 'Alipurduar', 'Barmer', 'Botad', 'Chennai', 'Churu', 'Devbhoomi Dwarka', 'Gir Somnath', 'Jaisalmer', 'Jamnagar', 'Kutch', 
             'Lahul & Spiti', 'Mahendragarh', 'Morbi', 'Nagaur', 'Patan', 'Porbandar', 'Rajkot'], 
    'Pearl Millet': ['Alappuzha', 'Alipurduar', 'Angul', 'Balasore', 'Balod', 'Bemetra', 'Bhadrak', 'Bhandara', 'Bolangir', 'Boudh', 'Chennai', 'Cuttack',                            'Dakshina Kannada', 'Dangs', 'Deogarh', 'Dhenkanal', 'Eranakulam', 'Gondia', 'Idukki', 'Jagatsinghapur', 'Jajapur', 'Jharsuguda', 'Kannur',                      'Kanyakumari', 'Kasaragod', 'Kendrapara', 'Khurda', 'Kodagu', 'Kollam', 'Kondagaon', 'Kottayam', 'Kozhikode', 'Kullu', 'Kurukshetra',                            'Lahul & Spiti', 'Malappuram', 'Mumbai City', 'Mungli', 'Palakkad', 'Palghar', 'Pathanamthitta', 'Pathankot', 'Puri', 'Raigad',                                  'Ratnagiri', 'Shamli', 'Sindhudurg', 'Sonepur', 'Sukma', 'Surajpur', 'Thane', 'Thiruvananthapuram', 'Thrissur', 'Tiruvarur', 'Udupi',                            'Uttara Kannada', 'Valsad', 'Wayanad'], 
    'Chickpea': ['Alappuzha', 'Alipurduar', 'Ariyalur', 'Chennai', 'Dakshina Kannada', 'Eranakulam', 'Hapur', 'Hyderabad', 'Idukki', 'Kannur', 'Kanyakumari',                     'Kasaragod', 'Kollam', 'Kottayam', 'Kozhikode', 'Malappuram', 'Mumbai City', 'Mumbai sub', 'Nagapattinam', 'Palakkad', 'Palwal',                                 'Pathanamthitta', 'Sindhudurg', 'Sukma', 'The Nilgiris', 'Thiruvananthapuram', 'Thrissur', 'Tiruvarur', 'Wayanad'], 
    'Groundnut': ['Alipurduar', 'Amritsar', 'Bageshwar', 'Bagpat', 'Balod', 'Barnala', 'Chamoli', 'Chennai', 'Eranakulam', 'Faridabad', 'Fatehgarh Sahib',                         'Fazilka', 'G.B.Nagar', 'Gurdaspur', 'Hapur', 'Hyderabad', 'Jind', 'Kaithal', 'Kannur', 'Karnal', 'Khunti', 'Kottayam', 'Kozhikode',                             'Kurukshetra', 'Mewat', 'Mumbai City', 'Narayanpur', 'Palwal', 'Panipat', 'Pathanamthitta', 'Pathankot', 'Ramgadh', 'Rudraprayag', 
                  'S.A.S Nagar', 'S.B.S Nagar', 'Shamli', 'Sonepat', 'Sukma', 'Taran Taran', 'Tehri Garhwal', 'Thrissur', 'Uttar Kashi', 'Wayanad'],                 'Sugarcane': ['Alipurduar', 'Almorah', 'Aravalli', 'Bageshwar', 'Barmer', 'Botad', 'Chamoli', 'Chennai', 'Chhota Udaipur', 'Churu', 'Dahod',                                   'Devbhoomi Dwarka', 'Gandhinagar', 'Hyderabad', 'Jalore', 'Khunti', 'Mehsana', 'Mumbai City', 'Neemuch', 'Palghar', 'Patan', 'Porbandar',                        'Raigad', 'Ramgadh', 'Ratnagiri', 'Rudraprayag', 'Thane', 'Uttar Kashi']}



if district in always_zero_yield_districts_dict[crop]:
    st.warning(f"{district} always has zero yield for {crop}.")
    st.success("Predicted Yield: 0")
else:
    feature_names = features_per_crop_season[(crop, season)]
    area_col = crop_area_cols[crop]
    input_values = {}

    for feature in feature_names:
        if feature == 'Dist_Code_Num':
            input_values[feature] = dist_code_num
            continue

        if feature == area_col:
            label = f"Enter {area_col}:"
        else:
            label = f"Enter {feature}:"
        val = st.number_input(label, min_value=0.0, step=0.01)
        input_values[feature] = val

if st.button("Predict Yield"):
    features_df = pd.DataFrame([input_values])
    model = models[(crop, season)]
    train_feature_names = model.feature_names_in_
    features_df = features_df[train_feature_names]
    predicted_yield = model.predict(features_df)[0]
    st.success(f"Predicted yield for {crop} in {season} season at {district}: {predicted_yield:.2f} Kg per ha")





