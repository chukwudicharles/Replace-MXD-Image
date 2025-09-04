#-------------------------------------------------------------------------------
# Name:         Replace MXD Image
# Purpose:      Replace Image in an MXD file (ArcMAP)
#
# Author:       Charles Owuama
#
# Created:     19/08/2025
# Copyright:   (c) Department of Planning, Lands and Heritage
#-------------------------------------------------------------------------------


import arcpy
import os

def replace_images_in_mxd(folder_path, new_image_path):
    arcpy.AddMessage("Starting the interactive image replacement process...")
    arcpy.AddMessage("Searching for MXD files in: {}".format(folder_path))
    arcpy.AddMessage("Replacing images with: {}".format(new_image_path))

    processed_count = 0
    replaced_count = 0
    error_count = 0

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".mxd"):
                mxd_path = os.path.join(root, file)
                print("Found MXD file: {}".format(mxd_path))
                arcpy.AddMessage("Processing MXD file: {}".format(mxd_path))
                processed_count += 1

                try:
                    mxd = arcpy.mapping.MapDocument(mxd_path)
                    
                    # Search specifically for PICTURE_ELEMENTS
                    layout_elements = arcpy.mapping.ListLayoutElements(mxd, 'PICTURE_ELEMENT')
                    images_replaced_in_mxd = 0

                    for element in layout_elements:
                        if element.name == 'WAPC logo 4 colour1':
                            element.sourceImage = new_image_path
                            arcpy.AddMessage("Replaced image in layout element: '{}' in '{}'".format(element.name, mxd_path))
                            images_replaced_in_mxd += 1
                            replaced_count += 1

                    if images_replaced_in_mxd > 0:
                        mxd.save()
                        arcpy.AddMessage("  Saved changes to: {}".format(mxd_path))
                    del mxd
                except arcpy.ExecuteError:
                    arcpy.AddError("  ArcPy error processing {}: {}".format(mxd_path, arcpy.GetMessages(2)))
                    error_count += 1
                except Exception as e:
                    arcpy.AddError("  An error occurred while processing {}: {}".format(mxd_path, e))
                    error_count += 1

    arcpy.AddMessage("Interactive image replacement process completed.")
    arcpy.AddMessage("Total MXD files processed: {}".format(processed_count))
    arcpy.AddMessage("Total images replaced: {}".format(replaced_count))
    if error_count > 0:
        arcpy.AddWarning("Total errors encountered: {}".format(error_count))

if __name__ == "__main__":
    # Get the folder path containing the mxd
    folder_path = raw_input("Enter the full path to the folder:")
    print ("You entered the folder path: {}".format(folder_path))

    # Define the new image path
    new_image_path = r"\\gisfileintprd\Resources\Logos\WAPC\WAPC Logo Colour.png"

    # Call the function to replace images
    replace_images_in_mxd(folder_path, new_image_path)