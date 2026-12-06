"""Reuse sealed pure helpers, never import upstream research producers."""
from pathlib import Path
import sys
K6=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(K6/'data/temp/arterial_traffic_exposure_4/code'))
from common import *
E4=D;E5=T/'arterial_traffic_exposure_5';D=T/'arterial_traffic_exposure_6'
A=K/'finding/assets'
SH=A/'taipei_road_network_geographic_case_studies'
BUR=A/'taipei_road_network_structure_accident_burden'
LOC=A/'taipei_intersection_nonintersection_accident_burden'
TEMP=A/'taipei_temporal_accident_burden'
JOINT=A/'taipei_joint_spatiotemporal_accident_burden'
INF=A/'taipei_final_temporal_inference_qualification'
