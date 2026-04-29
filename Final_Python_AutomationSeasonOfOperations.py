import arcpy
import os

arcpy.env.overwriteOutput = True



project_folder = r"C:\Users\aplumb\GISPython\FinalProjectCDrive\AutoSeasonOfOperation_CDrive"

gdb = os.path.join(project_folder, "AdvanceGIS_FinalProject.gdb")

season_of_operation = os.path.join(gdb, "SeasonOfOperation_new")
veg_proposal = os.path.join(gdb, "AltB_Ketchum_VegFireProposal")

clip_output = os.path.join(gdb, "Season_Of_Operation_ClipVegProposal")
intersect_output = os.path.join(gdb, "Season_Of_Operation_Intersect_VegProposal")

final_output = os.path.join(gdb, "Ketchum_SeasonOfOperation_Final")

season_field = "SeasonOfOp"
final_season_field = "FinalSeasonOfOperation"
acres_field = "GIS_ACRES"


for fc in [clip_output, intersect_output, final_output]:
    if arcpy.Exists(fc):
        arcpy.management.Delete(fc)


arcpy.analysis.Clip(
    in_features="Season_Of_Operation_New",
    clip_features="AltB_Ketchum_VegFireProposal",
    out_feature_class=r"C:\Users\aplumb\GISPython\FinalProjectCDrive\AutoSeasonOfOperation_CDrive\AutoSeasonofOperation.gdb\Season_Of_Operation_Clip",
    cluster_tolerance=None
)


arcpy.analysis.Intersect(
    in_features="Season_Of_Operation_Clip #;AltB_Ketchum_VegFireProposal #",
    out_feature_class=r"C:\Users\aplumb\GISPython\FinalProjectCDrive\AutomatingSeasonOfOpperation_CDrive\AutomatingSeasonOfOpperation_CDrive.gdb\SeasonOfOperation_Int",
    join_attributes="ALL",
    cluster_tolerance=None,
    output_type="INPUT"
)

arcpy.management.AddField(
    in_table="SeasonOfOperation_Int",
    field_name="SeasonOfOperation1",
    field_type="TEXT",
    field_precision=None,
    field_scale=None,
    field_length=50,
    field_alias="SeasonOfOperation1",
    field_is_nullable="NULLABLE",
    field_is_required="NON_REQUIRED",
    field_domain=""
)

arcpy.management.CalculateField(
    in_table="SeasonOfOperation_Int",
    field="SeasonOfOperation1",
    expression="1",
    expression_type="PYTHON3",
    code_block="",
    field_type="TEXT",
    enforce_domains="NO_ENFORCE_DOMAINS"
)

arcpy.management.SelectLayerByAttribute(
    in_layer_or_view="SeasonOfOperation_Int",
    selection_type="NEW_SELECTION",
    where_clause="SeasonOfOp IN (0, 2)",
    invert_where_clause=None
)

arcpy.management.CalculateField(
    in_table="SeasonOfOperation_Int",
    field="SeasonOfOperation1",
    expression="2",
    expression_type="PYTHON3",
    code_block="",
    field_type="TEXT",
    enforce_domains="NO_ENFORCE_DOMAINS"
)

arcpy.management.SelectLayerByAttribute(
    in_layer_or_view="SeasonOfOperation_Int",
    selection_type="NEW_SELECTION",
    where_clause="SeasonOfOp IN (3, 4, 5)",
    invert_where_clause=None
)

arcpy.management.CalculateField(
    in_table="SeasonOfOperation_Int",
    field="SeasonOfOperation1",
    expression="3",
    expression_type="PYTHON3",
    code_block="",
    field_type="TEXT",
    enforce_domains="NO_ENFORCE_DOMAINS"
)

arcpy.management.CalculateGeometryAttributes(
    in_features="SeasonOfOperation_Int",
    geometry_property="GIS_ACRES AREA_GEODESIC",
    length_unit="",
    area_unit="ACRES_US",
    coordinate_system='PROJCS["NAD_1983_UTM_Zone_15N",GEOGCS["GCS_North_American_1983",DATUM["D_North_American_1983",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Transverse_Mercator"],PARAMETER["False_Easting",500000.0],PARAMETER["False_Northing",0.0],PARAMETER["Central_Meridian",-93.0],PARAMETER["Scale_Factor",0.9996],PARAMETER["Latitude_Of_Origin",0.0],UNIT["Meter",1.0]]',
    coordinate_format="SAME_AS_INPUT"
)

arcpy.analysis.Statistics(
    in_table="SeasonOfOperation_Int",
    out_table=r"C:\Users\aplumb\GISPython\FinalProjectCDrive\AutomatingSeasonOfOpperation_CDrive\AutomatingSeasonOfOpperation_CDrive.gdb\SeasonOfOperation_Int_SummaryStats2",
    statistics_fields="GIS_ACRES MAX",
    case_field="SETTING_ID",
    concatenation_separator=""
)

arcpy.analysis.TableSelect(
    in_table="SeasonOfOperation_Int",
    out_table=r"C:\Users\aplumb\GISPython\FinalProjectCDrive\AutomatingSeasonOfOpperation_CDrive\AutomatingSeasonOfOpperation_CDrive.gdb\SeasonOfOperatio_TableSelect",
    where_clause="GIS_ACRES = MAX_GIS_ACRES"
)

arcpy.management.JoinField(
    in_data="AltB_Ketchum_VegFireProposal",
    in_field="SETTING_ID",
    join_table="SeasonOfOperatio_TableSelect",
    join_field="SETTING_ID",
    fields="MAX_GIS_ACRES;SeasonOfOperation1",
    fm_option="NOT_USE_FM",
    field_mapping=None,
    index_join_fields="NO_INDEXES"
)


