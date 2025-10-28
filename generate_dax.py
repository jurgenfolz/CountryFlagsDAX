import pandas as pd
import re

df = pd.read_csv('data.csv')

def clean_svg_string(svg_string):
    """
    Clean SVG string by removing line breaks and extra whitespace
    """
    # Remove line breaks and whitespaces
    cleaned = re.sub(r'\s+', ' ', svg_string.replace('\n', '').replace('\r', ''))
    return cleaned.strip()

def create_dax_switch_function(df):
    """
    Convert DataFrame to DAX SWITCH function format that maps ISO3 to SVG flags
    """
    lines = [
        'DEFINE',
        '',
        'FUNCTION KlausFolz.CountryFlags.GetFlagWithISO3 = (ISO3: string) =>',
        '    SWITCH(',
        '        ISO3,'
    ]
    
    for index, row in df.iterrows():
        iso3 = row['ISO3']
        svg_flag = row['SVG Flag']
        
        # Clean the SVG string
        svg_flag_cleaned = clean_svg_string(svg_flag)
        svg_flag_escaped = svg_flag_cleaned.replace('"', '""')
        line = f'        "{iso3}", "{svg_flag_escaped}"'
        
        # Add comma except for the last row
        if index < len(df) - 1:
            line += ','
        
        lines.append(line)
    
    lines.append('    )')
    
    return '\n'.join(lines)



df_no_svg = df.drop(columns=['SVG Flag'])
df_no_svg.to_clipboard(index=False)

# Generate the DAX SWITCH function
switch_function = create_dax_switch_function(df)

# Save the SWITCH function
switch_filename = 'dax_flag_switch_function.txt'
with open(switch_filename, 'w', encoding='utf-8') as f:
   f.write(switch_function)


