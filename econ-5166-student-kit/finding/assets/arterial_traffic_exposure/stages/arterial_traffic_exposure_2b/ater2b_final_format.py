"""Presentation-only final NA clarification; no GIS or source processing replay."""
from ater2b_common import *
rr=rows(OUT/'expansion_before_after_comparison.csv')
for r in rr:
 if r['assessed']=='False':r.update(positive_effective_villages=None,nonmicro_candidate_villages=None,candidate_districts=None,corridors=None)
table('expansion_before_after_comparison.csv',rr)
save('evidence/final_review_record.json',dict(reviewed=now(),summary_NA_clarification='All predecessor unassessed motorcycle summary counts and district sets NA, consistent with village-level NA. No new data or qualification.',figures_visually_viewed=['Urban_surface_candidate_before_after.png','羅斯福路_reviewed_corridor.png','中山北路_reviewed_corridor.png'],source_images='All selected intersection source contacts and four section PDFs viewed; not every embedded object. No field review.',kernel='Original sandbox security connection WinError5; approved original DSSI local clean saved-result review, no safety/ACL/package/kernel changes',numerical_source_and_old_seal_verification='Final independent verifier will reseal after formatting; old expected SHA never replaced'))
print('Unassessed summary counts now NA')
