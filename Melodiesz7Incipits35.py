# Input- is two Incipits, from cantus.z7.ods, and missal.z7.ods (Gregorian Missal).  Output the relational database key, pg, into cantusnn.z7.ods for Alleluia.
# ...eventually intend to put pg into cantusnn.z8.ods for Scrape non-Alleluias.
### import numpy
import os
import pandas
import re 
from pathlib import Path

textmissal = "missal.z7.ods"
textcantus = "cantus04.z7.ods"
directory01 = Path("/home/art/NABCprep")
### text  = "/home/art/NABCprep/just_z2ods.txt"
### directory01 = Path("/home/art/Alleluia")

os.chdir(directory01)
print(f"The current working directory is: {Path.cwd()}")
    
dataframe03 = pandas.read_excel(textmissal, engine="odf")
dataframe02 = dataframe03.copy()

dataframe05 = pandas.read_excel(textcantus, engine="odf")
dataframe04 = dataframe05.copy()
name_col = "incipitcantus" 

dataframe04["incipitcantus"] = dataframe04["incipitcantus"].str.replace("Alleluia ", "")
dataframe04["incipitcantus"] = dataframe04["incipitcantus"].str.replace("*", "")

# Copy the 4th column data into the 2nd column, leaving both headings intact.
# Use zero-based indexing to make incipitmissal values merely nonblank,

dataframe04.iloc[:, 1] = dataframe04.iloc[:, 3]

def find_one_word_matches(text04, text02):
#   Extracts 2-word subsets from text04 and searches for any 1-word
#   consecutive sequence inside text02 using re.search() 
    if (dataframe04["genre"] == "Al").all() or (dataframe04["genre"] == "AlV").all():
        pass
    else:
         return False
       
    if pandas.isna(text04) or pandas.isna(text02):
        return False
# Clean and split text into individual words.    
    words04 = re.findall(r"\b\w+\b", str(text04))

# Loop through words04 to define 2-word subsets.
    for i in range(len(words04) - 1):
        subset_2 = words04[i : i + 2]

#       Generate all 1-word sequences from this 2-word subset.
#       Neglect factorials in range.

#        for j in range(2):
#       Try to search from the top, not from where left off.
        for j, row in dataframe04.iterrows(): 
#        for j, row in str(text04).iterrows():
            k = j + 1
            sequence_1 = subset_2[j : k]
 
#             Join them back into a string pattern wirh word boundaries.
            search_pattern = r"\b" + re.escape(" ".join(sequence_1)) + r"\b" 
            print(f"the search pattern is: ", {search_pattern})
  
#           Use re.search() to find the exact sequence in text02.
#           Do not ignore upper vs lower case.
#            if re.search(search_pattern, str(text02), re.IGNORECASE):
            if re.search(search_pattern, str(text02)):
                print(f"Match found! '{' '.join(sequence_1)}' exists in {text02}")
                return True
      
# Loop through columns present in both dataframes.
common_columns = set(dataframe04.columns).intersection(dataframe02.columns)

for col in common_columns:      
    if col == "page":
# Skip the for loop duplication of results in both common columns.
        continue

    print(f"Scanning column: {col}") 
#   Loop through rows by index to compare exact same cell positions.
#    for idx in dataframe04.index:
#       Extract the [0] first word of each column.
    first_word_col4 = dataframe04['incipitmissal'].str.split().str[0]
    first_word_col2 = dataframe02['incipitmissal'].str.split().str[0] 
    first_word_match = first_word_col4.isin(first_word_col2.to_list())    
#        first_word_match = first_word_col4.values == first_word_col2.values
#        first_word_match = first_word_col4.reset_index(drop=True) == first_word_col2.reset_index(drop=True)
#        if first_word_match.item
    print(f"First word match is:{first_word_match.to_string()}")
#    for idx in dataframe04.index:
#    print(f"first word match is:{first_word_match.to_list()}")
    if first_word_match.any():
#           Define a non-blank database key field for cantus, named 'page' from the missal.
#            dataframe04.iloc[idx, 0] = dataframe02.iloc[idx, 0].astype
#            dataframe04.astype.loc[idx, 0] = dataframe02.loc[idx, 0]
#            if dataframe04.iloc[idx, 0] == dataframe04["page"]:
#                pass
#            else:
#            if dataframe04.iloc[idx, 0].empty():
        for idx in dataframe04.index:
            if pandas.isna(dataframe04.iloc[idx, 0]):
                if idx in dataframe02.index:
                    cell_val04 = dataframe04.at[idx, col] 
                    cell_val02 = dataframe02.at[idx, col]

#                pass
#            else:  
#                dataframe04.iloc[idx, 0] = dataframe02.iloc[idx, 0]

                    if find_one_word_matches(cell_val04, cell_val02):
#                        print(f"-> Row index: {idx}, Column: {col}\n")
                        print(f"-> Column: {col}, Row index: {idx}\n")
#                       Define a non-blank database key field for cantus, the page from the missal.  
                        if idx == '':
                            continue
                        else:
                            dataframe04.iloc[idx, 0] = dataframe02.iloc[idx, 0]

# cantus_series = dataframe04[name_col]
# add stuff
# for cantus_entry in cantus_series :
#     prefix_removed = re.sub(r"^Alleluia\s+", "", str(cantus_entry))
#    print(f"prefix removed is: {str(prefix_removed)}")
#    dele_trailing_star =  prefix_removed.rstrip("*")
#    print(f"de le trailing star is: {str(dele_trailing_star)}")

# Write the series to the dataframe.



dataframe04.to_excel("cantusparsesource" + ".z7" + ".ods", index=False, engine="odf")

 



# The indices are 0 and 1.  The second column, incipitmissal, has index 1.

col_name = "incipitmissal"
print(f"col name of missal.z7: {col_name}")
col_idx = dataframe02.columns.get_loc(col_name)
print(f"column index of missal.z7: {col_idx}")
# Find rows where the column matches dataframe05. 
# The col+3 bypasses (0) page (1) incipitmissal (2) marginalia, to land on incipitcantus.

missal_series = dataframe02[col_name]
print(type(missal_series))

matching_rows = dataframe02[col_name].isin(dataframe05["incipitcantus"])
print(f"matching_rows is: {matching_rows}")
for row_idx in dataframe02.index[matching_rows]:
    print(f"Row: {row_idx}, Column: {col_idx}")


# Extract words as a Python list from a database cell.
### dataframe02['words_list'] = dataframe02['text01'].str.findall(r'\w+')
### print(dataframe02.head())


### with open( text, 'r', encoding='utf-8') as t:
###     list_of_filenames_to_read = [line.strip() for line in t]
###    print(f"list of filenames to read is: {list_of_filenames_to_read}")
### 
### 
### for current_file in list_of_filenames_to_read: 
###    dataframe03 = pandas.read_excel(current_file, engine="odf")
    
# print(dataframe03.head())

### dataframe05 = pandas.read_excel(textcantus, engine="odf")
# print(dataframe05.head())                                   

###     dataframe02 = dataframe03.copy()
###     dataframe02.columns = ['', 'Page', 'Melody', 'Lyrics', 'Volpiano']
# The column label, Page, refers to a page number in the Gregorian Missal.
# The column label, Melody, refers to the output Volpiano to be converted to a musicxml score.
# The column label, Lyrics, modifies The Syllables heading of  z3scaffold.ods.
# The column label, Volpiano, refers to the input Volpiano coming from cantus.ods. 
###     score_title_minus_dot_z2_dot_ods = current_file[:-7]
###     title_of_score = str(score_title_minus_dot_z2_dot_ods)
###     dataframe02.to_excel(title_of_score + ".z5" + ".ods", engine="odf")
# Swap the .z2.ods suffix for the .z5.ods spreadsheet suffix.  

###    dataframe04 = pandas.read_excel(title_of_score + ".z5" +
###  ".ods", sheet_name="Sheet1", dtype="str", engine="odf", col="Volpiano")

# ".ods", sheet_name="Sheet1", index_col="Page", dtype="str", engine="odf", usecols=["Page", "Melody", "Lyrics", "Volpiano"])

# Get the current Vo]piano melody by translating English to Latin.
# Prepare for dataframe05.

###     for currentCantusLine in ....
###        if feast = "Ascensio Domini"    
###             do something
###             elseif feast = dummy
###                do something
###                else 
###                     print(f,"Must manually transcribe ", currentfile)






       
###     dataframe04.to_excel(title_of_score + ".z5" + ".ods", sheet_name="sheet1", engine="odf") 

# The middle 2 characters, such as z1, are a Jackson methodology ordering of CodeZ, the back-end code. 
  
