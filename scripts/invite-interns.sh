#!/bin/bash
# Bulk invite interns as collaborators to stream repos
# Run: bash scripts/invite-interns.sh
# Requires: gh auth login (with org admin access)
# Permission: "push" = can fork, clone, push to their branches, open PRs
# Change to "pull" if you want read-only (they can still fork public repos)

echo "Inviting Stream B interns to LifeAtlas/datacenter-flow..."
gh api repos/LifeAtlas/datacenter-flow/collaborators/daksh-garg -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/abhinav-chaudhary -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/varshit-pratap-singh-bhadauria -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/Touqeer-Hamdani -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/aditi-mehta -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/ananyaa-m -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/Priyanshu-BHardwaj -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/rahul_bijarnia -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/khushi-garg -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/lavanya-parashar -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/saima-afroz -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/sonal-yadav -X PUT -f permission=push
gh api repos/LifeAtlas/datacenter-flow/collaborators/bharath-raju -X PUT -f permission=push
echo "Stream B: 13 invites sent."

echo ""
echo "Inviting Stream B interns to LifeAtlas/DataCenterBackend..."
gh api repos/LifeAtlas/DataCenterBackend/collaborators/daksh-garg -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/abhinav-chaudhary -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/varshit-pratap-singh-bhadauria -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/Touqeer-Hamdani -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/aditi-mehta -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/ananyaa-m -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/Priyanshu-BHardwaj -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/rahul_bijarnia -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/khushi-garg -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/lavanya-parashar -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/saima-afroz -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/sonal-yadav -X PUT -f permission=push
gh api repos/LifeAtlas/DataCenterBackend/collaborators/bharath-raju -X PUT -f permission=push
echo "Stream B backend: 13 invites sent."

echo ""
echo "Inviting Stream C interns to Life-Atlas/lifeatlas-core-test2..."
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/aadyant-sood -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/jaivardhan-singh -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/harshit-kumar -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/kailash-narayana-prasad -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/sania-gurung -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/yashika-verma -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/naman-anand -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/Dia-vats -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/devikahooda775 -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/srishti-gusain -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/anupaul-saikia -X PUT -f permission=push
gh api repos/Life-Atlas/lifeatlas-core-test2/collaborators/abhishek2006 -X PUT -f permission=push
echo "Stream C: 12 invites sent."

echo ""
echo "Stream A (Boardy): repo not created yet. Run this section after repo is created."
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/sanskriti -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/shubham-kumar -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/shourya-solanki -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/yashm0910 -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/praveen-singh -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/aryan -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/ankit-kumar-singh -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/Jahanvi3005 -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/vansh_singhal -X PUT -f permission=push
# gh api repos/LifeAtlas/BOARDY_REPO/collaborators/adil_islam -X PUT -f permission=push

echo ""
echo "Done. Interns will receive email invites from GitHub."
echo "They must accept the invite before they can fork private repos."
