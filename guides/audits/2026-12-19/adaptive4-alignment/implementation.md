# Adaptive4 alignment and delivery

Job `C23Nhu04TqCjfTEO56vnP3yKkScO1` ran Recipes `2aeff8d` and landed Cortex `cb78fc93`. The following changes address the recipe behavior observed in that run. The GitHub Actions investigation is out of scope.

| Evidence from the job | Change in Recipes |
| --- | --- |
| Cortex's board matcher declined current Adaptive4 forms because they offered reply uploads. The independent review at chapter 104 passed with earlier examples. | Question forms retain the report and comments. Reply uploads remain available on open feedback. Owner and independent review now call for a current producer example, the consumer path taken and any missing evidence. |
| Chapters 115 and 130 asked for release through a reply-only form and received “yes.” The person had to answer again at chapters 195 and 210. | The owner specifies the decision it needs. C2 maps `deliver` to the result and merge action. A requested decision on a verified change sent as ordinary clarification returns to the owner before presentation. Feedback and requests for changes preserve the release boundary. |
| At chapters 140, 155 and 170 the owner selected `interview` while describing a queue submission. At 267 it selected the same activity to diagnose a failure. | The owner now has a distinct `generate_questions` choice. C2 presents progress for generation, identifies the last selection and supplies guidance for the current release or consumer state. The structured choice still controls dispatch. |
| The first three generation attempts could not obtain the required secret. The last attempt selected unsuitable source material. | A missing key gets its own diagnostic. Provider failures return control without exposing upstream text or offering a generation retry on the immediately following decision. The owner can write questions directly. Invalid source selections can be corrected separately. |

The [gateway guide](../../../adaptive4/ASKME.md) covers the pinned operation and the tenant settings. The tenant operator owns the credential and gateway access. This change leaves existing jobs, tenant settings and Cortex untouched.

The [checks](test-results.md) establish form compatibility and release behavior. A future [behavior comparison](../../../adaptive4/BEHAVIOR_EVALUATIONS.md) should count misrouted activities, repeated generation attempts and avoidable human exchanges per job. A clearer activity name cannot by itself guarantee the owner's choice.
