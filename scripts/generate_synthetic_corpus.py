"""
Synthetic Corpus Generator for Claims Adjudication Assistant.
Generates >= 30 comprehensive, structured policy documents adhering to AC-01 and NFR-03.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any

BASE_DIR = Path(__file__).resolve().parent.parent
CORPUS_DIR = BASE_DIR / "data" / "synthetic_corpus"


def create_sample_documents() -> List[Dict[str, Any]]:
    docs = [
        # ==========================================
        # 1. AUTO POLICIES (8 Documents)
        # ==========================================
        {
            "document_id": "AUTO_POL_001",
            "title": "Commercial Auto Standard Policy 2024",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "2.4",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Liability Coverage",
                    "description": "Third-party bodily injury and property damage provisions.",
                    "clauses": [
                        {
                            "clause_id": "1.1.1",
                            "title": "Bodily Injury Liability",
                            "text": "The insurer will pay damages for bodily injury for which any insured becomes legally responsible because of an auto accident. Maximum limit is $500,000 per occurrence. Duty to defend ends when our limit of liability has been exhausted by payment of judgments or settlements.",
                            "conditions": ["Valid commercial driver license", "Vehicle operated within policy territory", "Vehicle listed on schedule of covered autos"],
                            "exclusions": ["Intentional injury caused by the insured", "Liability assumed under non-insured contracts", "Injuries covered under worker compensation statutes"],
                            "required_docs": ["Police accident report", "Third-party medical demand letter", "Recorded statement of insured driver"],
                            "settlement_rule": "Subject to single limit of $500,000 per accident."
                        },
                        {
                            "clause_id": "1.1.2",
                            "title": "Property Damage Liability",
                            "text": "Covers physical damage to third-party tangible property including loss of use resulting from an accident involving the covered commercial auto.",
                            "conditions": ["Accident must occur during policy period", "Driver must be an authorized permissive user"],
                            "exclusions": ["Property owned by, rented to, or in the care, custody, or control of the insured", "Pollution discharge unless sudden and accidental from operating fluids"],
                            "required_docs": ["Third-party repair estimate", "Photos of third-party property damage", "Proof of ownership of damaged property"],
                            "settlement_rule": "Settled at actual cash value or fair market repair cost, whichever is less."
                        }
                    ]
                },
                {
                    "section_id": "SEC_02",
                    "title": "Physical Damage - Collision",
                    "description": "Direct and accidental loss to covered commercial vehicle caused by collision.",
                    "clauses": [
                        {
                            "clause_id": "2.1.1",
                            "title": "Collision Loss Definition & Coverage",
                            "text": "We will pay for direct, sudden, and accidental physical loss to a covered auto caused by collision with another object or overturn of the covered auto, minus the applicable deductible of $1,000.",
                            "conditions": ["Applicable $1,000 collision deductible", "Timely notice of loss within 14 days", "Vehicle must be made available for inspection prior to repair"],
                            "exclusions": ["Wear and tear, freezing, mechanical breakdown", "Tire blowouts unless resulting directly from concurrent collision", "Diminution in value following repair"],
                            "required_docs": ["Two independent licensed body shop repair estimates", "Police accident report", "Current odometer reading certificate"],
                            "settlement_rule": "Lesser of Actual Cash Value (ACV) minus $1,000 deductible or cost to repair with like kind and quality (LKQ) parts."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_002",
            "title": "Comprehensive Physical Damage & Glass Endorsement",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.8",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Comprehensive Perils",
                    "description": "Non-collision physical damage coverages.",
                    "clauses": [
                        {
                            "clause_id": "3.1.1",
                            "title": "Comprehensive Loss - Weather & Falling Objects",
                            "text": "Covers direct accidental loss caused by missiles or falling objects, fire, theft, explosion, earthquake, windstorm, hail, flood, vandalism, riot, or contact with a bird or animal. Subject to $500 comprehensive deductible.",
                            "conditions": ["Notice of loss within 30 days", "Proof of weather event corroboration via official meteorological data"],
                            "exclusions": ["Mechanical failure", "Damage caused by dampness, rot, or mold over time", "Freezing of cooling systems without antifreeze"],
                            "required_docs": ["Comprehensive claim proof form", "Photos of vehicle damage", "Certified repair estimate"],
                            "settlement_rule": "Actual cash value minus $500 deductible. Zero deductible for windshield chip repair."
                        },
                        {
                            "clause_id": "3.1.2",
                            "title": "Full Glass Safety Waiver",
                            "text": "If safety glass repair or replacement is performed by an authorized network facility, the $500 comprehensive deductible is waived in full for windshield replacement.",
                            "conditions": ["Service performed by preferred network glazier", "OEM glass approved only if aftermarket glass is unavailable for vehicles under 2 years old"],
                            "exclusions": ["Tinting aftermarket film replacement exceeding $100"],
                            "required_docs": ["Itemized glazier invoice", "Pre-repair glass damage photo"],
                            "settlement_rule": "100% direct insurer billing with zero out-of-pocket deductible to insured."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_003",
            "title": "Uninsured and Underinsured Motorist Addendum",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.2",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "UM/UIM Benefits",
                    "description": "Protection against drivers lacking adequate insurance.",
                    "clauses": [
                        {
                            "clause_id": "4.1.1",
                            "title": "Uninsured Motorist Bodily Injury",
                            "text": "Pays compensatory damages for bodily injury sustained by an insured caused by an uninsured motor vehicle, hit-and-run driver, or an insurer that becomes insolvent.",
                            "conditions": ["Hit-and-run vehicle must make actual physical contact with covered auto", "Police report filed within 24 hours of hit-and-run incident"],
                            "exclusions": ["Settling with at-fault party without insurer prior written consent", "Insured occupying unlisted owned vehicle"],
                            "required_docs": ["Certified 24-hour police report", "Exhaustion of at-fault driver policy limits confirmation", "Complete itemized medical records and billing"],
                            "settlement_rule": "Difference between total verified medical damages and recovery from third-party, up to $250,000 limit."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_004",
            "title": "Rental Reimbursement and Roadside Assistance Schedule",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.1",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Transportation Expense",
                    "description": "Temporary substitute vehicle reimbursement.",
                    "clauses": [
                        {
                            "clause_id": "5.1.1",
                            "title": "Rental Vehicle Allowance",
                            "text": "Reimburses actual rental vehicle charges incurred up to $50 per day to a maximum of $1,500 (30 days) while the covered auto is inoperable due to a covered collision or comprehensive loss.",
                            "conditions": ["Primary physical damage claim must be active and approved", "Rental begins on date covered auto enters repair facility"],
                            "exclusions": ["Fuel charges, optional damage waivers, toll fees, and navigation rental charges"],
                            "required_docs": ["Signed rental contract from licensed rental agency", "Itemized rental receipt showing daily charge breakdown"],
                            "settlement_rule": "Direct reimbursement of daily fee up to $50/day max 30 days."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_005",
            "title": "Commercial Fleet Transportation Gap Coverage",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Loan/Lease Gap Endorsement",
                    "description": "Covers financial shortfall between ACV and lease payoff upon total loss.",
                    "clauses": [
                        {
                            "clause_id": "6.1.1",
                            "title": "Total Loss Lease Shortfall Payment",
                            "text": "In the event of an approved total loss to a leased or financed fleet vehicle, we pay the difference between the Actual Cash Value and the outstanding lease/loan principal balance, up to 25% of the vehicle ACV.",
                            "conditions": ["Vehicle declared total loss under primary physical damage coverage", "Primary ACV settlement disbursed"],
                            "exclusions": ["Past due lease payments, rollover balances from previous loans, early termination fees"],
                            "required_docs": ["Lender payoff verification statement", "Original lease agreement", "Total loss valuation summary"],
                            "settlement_rule": "Gap amount = Net Outstanding Principal minus Primary ACV Payout."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_006",
            "title": "Rideshare and Delivery TNC Endorsement",
            "document_type": "policy_wording",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "2.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Transportation Network Company (TNC) Periods",
                    "description": "Coverage gaps during ridesharing phases.",
                    "clauses": [
                        {
                            "clause_id": "7.1.1",
                            "title": "Period 1 - App On Without Match",
                            "text": "Provides secondary excess liability and contingent comprehensive/collision coverage while the TNC application is active and the driver is waiting for a match request.",
                            "conditions": ["Driver must maintain active personal auto policy with TNC endorsement", "Proof of TNC digital log at time of incident"],
                            "exclusions": ["Period 2 (en route to pickup) and Period 3 (passenger on board) are covered exclusively by primary commercial TNC policy"],
                            "required_docs": ["TNC app activity audit log", "Denial of primary coverage letter from TNC carrier", "Police accident report"],
                            "settlement_rule": "Contingent liability limit of $50,000/$100,000/$25,000."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_007",
            "title": "Auto Total Loss Valuation and Salvage Guide",
            "document_type": "claims_manual",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "3.1",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Constructive Total Loss Determination",
                    "description": "Formula and threshold for declaring a vehicle constructive total loss.",
                    "clauses": [
                        {
                            "clause_id": "8.1.1",
                            "title": "Total Loss Threshold (TLT) Formula",
                            "text": "A vehicle is deemed a Constructive Total Loss when Estimated Cost of Repairs plus Estimated Salvage Value exceeds 75% of the pre-accident Actual Cash Value (Repair Cost + Salvage Value > 0.75 * ACV).",
                            "conditions": ["Estimate performed using approved collision estimating software (Mitchell/CCC)", "Structural unibody frame damage inspected"],
                            "exclusions": ["Cosmetic hail damage not affecting roadworthiness does not qualify for constructive total loss unless repairs exceed 80% ACV"],
                            "required_docs": ["Certified teardown repair estimate", "Third-party ACV market valuation report", "Guaranteed salvage auction bid"],
                            "settlement_rule": "ACV plus applicable sales tax and title transfer fees minus salvage retention if insured keeps vehicle."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "AUTO_POL_008",
            "title": "Commercial Auto Exclusions and General Limitations",
            "document_type": "exclusion_schedule",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.5",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "General Auto Exclusions",
                    "description": "Non-covered auto use cases and hazards.",
                    "clauses": [
                        {
                            "clause_id": "9.1.1",
                            "title": "Racing and Demolition Exclusion",
                            "text": "Coverage does not apply to any vehicle while being operated in, or practicing for, any prearranged or organized racing, speed contest, demolition, or stunting contest.",
                            "conditions": ["Enforceable across all physical damage and liability coverages"],
                            "exclusions": ["All claims occurring on tracks, speedways, or designated racing facilities"],
                            "required_docs": ["Incident location report", "Police investigation summary", "Social media / eyewitness corroboration"],
                            "settlement_rule": "Strict claim declination."
                        },
                        {
                            "clause_id": "9.1.2",
                            "title": "Unlisted Driver and Revoked License Exclusion",
                            "text": "No coverage is provided under any section of this policy while a covered vehicle is operated by any individual whose driver license is suspended, expired, or revoked at the time of loss.",
                            "conditions": ["Verified against state department of motor vehicles records"],
                            "exclusions": ["Inadvertent permissive use without reasonable inquiry into driver licensing status"],
                            "required_docs": ["State certified DMV driving history record on date of loss"],
                            "settlement_rule": "Total claim denial and reservation of rights."
                        }
                    ]
                }
            ]
        },

        # ==========================================
        # 2. PROPERTY POLICIES (8 Documents)
        # ==========================================
        {
            "document_id": "PROP_POL_001",
            "title": "Commercial Property Multi-Peril Policy 2024",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "3.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Building and Personal Property Coverage",
                    "description": "Covers commercial buildings and business personal property.",
                    "clauses": [
                        {
                            "clause_id": "10.1.1",
                            "title": "Direct Physical Loss - Fire and Lightning",
                            "text": "We will pay for direct physical loss of or damage to Covered Property at the premises described in the Declarations caused by or resulting from Fire or Lightning.",
                            "conditions": ["Fire department operational at premises", "Arson investigation cleared by municipal fire marshal"],
                            "exclusions": ["Loss caused by fire intentionally set by or with connivance of the named insured"],
                            "required_docs": ["Official Fire Marshal Incident Report", "Sworn Statement in Proof of Loss", "Certified public adjuster structural repair estimate"],
                            "settlement_rule": "Replacement Cost Basis if 80% coinsurance condition is met; otherwise Actual Cash Value."
                        },
                        {
                            "clause_id": "10.1.2",
                            "title": "Windstorm and Hail Damage",
                            "text": "Covers direct physical damage to building exterior and roof envelope caused by windstorm or hail. Interior damage is covered only if roof or walls first sustain exterior damage created by the direct force of wind or hail.",
                            "conditions": ["$2,500 dedicated Wind/Hail deductible", "Notice given within 60 days of weather catastrophe"],
                            "exclusions": ["Frost, cold weather, ice, snow or sleet, whether wind-driven or not, unless roof opening occurs first"],
                            "required_docs": ["Pre-loss roof maintenance records", "Licensed roofing engineer inspection report", "NOAA storm storm-cell track"],
                            "settlement_rule": "Lesser of cost to repair damaged slope or full roof replacement if damaged area exceeds 25% of total roof square footage."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_002",
            "title": "Water Backup and Sump Pump Overflow Endorsement",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.4",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Water Backup Coverage",
                    "description": "Specific coverage for drain and sump failures.",
                    "clauses": [
                        {
                            "clause_id": "11.1.1",
                            "title": "Sump Pump Overflow and Sewer Backup",
                            "text": "We will pay up to the endorsed sublimit of $25,000 for direct physical loss caused by water or water-borne material which backs up through sewers or drains or overflows from a sump pump located within the insured building.",
                            "conditions": ["Sump pump mechanical failure due to power outage or pump burnout", "Dedicated endorsement scheduled on policy declarations"],
                            "exclusions": ["Surface water, flood, tidal wave, or overflow of any natural body of water entering structure through doors or windows"],
                            "required_docs": ["Licensed plumber failure diagnosis report", "Water mitigation dry-out psychrometric logs", "Itemized basement contents inventory"],
                            "settlement_rule": "Actual incurred emergency dry-out plus damaged personal property up to $25,000 aggregate sublimit minus $1,000 deductible."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_003",
            "title": "Business Income and Extra Expense Coverage Form",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "2.2",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Business Interruption Loss",
                    "description": "Compensation for lost operating revenue during repair period.",
                    "clauses": [
                        {
                            "clause_id": "12.1.1",
                            "title": "Actual Loss Sustained During Period of Restoration",
                            "text": "We will pay for the actual loss of Business Income you sustain due to the necessary suspension of your operations during the period of restoration caused by direct physical loss to property at described premises by a Covered Peril.",
                            "conditions": ["72-hour waiting period deductible applies before income loss calculation commences", "Operations must resume as quickly as reasonably possible"],
                            "exclusions": ["Loss caused by suspension, lapse, or cancellation of any license, lease, or contract unless directly resulting from covered damage"],
                            "required_docs": ["Previous 24 months audited profit and loss statements", "Monthly business income report", "Utility shutdown records"],
                            "settlement_rule": "Net Income before taxes plus continuing normal operating expenses including payroll incurred during period of restoration."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_004",
            "title": "Commercial Property General Exclusion Schedule",
            "document_type": "exclusion_schedule",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "2.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Standard Statutory Exclusions",
                    "description": "Perils strictly excluded across all basic commercial property forms.",
                    "clauses": [
                        {
                            "clause_id": "13.1.1",
                            "title": "Earth Movement and Subsidence Exclusion",
                            "text": "We will not pay for loss or damage caused directly or indirectly by Earthquake, landslide, mine subsidence, sinkhole collapse, or earth sinking, rising, or shifting, regardless of any other cause or event contributing concurrently or in any sequence to the loss.",
                            "conditions": ["Applies anti-concurrent causation language across all building structures"],
                            "exclusions": ["Direct loss by resulting fire or explosion is covered under standard fire terms"],
                            "required_docs": ["Geotechnical engineer soils report", "Seismological data from USGS"],
                            "settlement_rule": "Complete denial of structural foundation and slab claims resulting from earth shift."
                        },
                        {
                            "clause_id": "13.1.2",
                            "title": "Flood, Surface Water, and Inundation Exclusion",
                            "text": "We will not pay for loss caused by Flood, surface water, waves, tidal water, overflow of any body of water, or spray from any of these, whether driven by wind or not.",
                            "conditions": ["Enforceable unless separate National Flood Insurance Program (NFIP) or Commercial Flood Endorsement is purchased"],
                            "exclusions": ["Applies to all stormwater rising above finished ground floor level"],
                            "required_docs": ["FEMA flood zone map", "Hydrology inundation report"],
                            "settlement_rule": "Total claim denial under standard commercial property policy."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_005",
            "title": "Commercial Equipment Breakdown & Boiler Machinery Endorsement",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.6",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Machinery Breakdown",
                    "description": "Mechanical and electrical breakdown perils.",
                    "clauses": [
                        {
                            "clause_id": "14.1.1",
                            "title": "Sudden and Accidental Mechanical Breakdown",
                            "text": "Covers direct physical damage to covered equipment caused by sudden and accidental breakdown of mechanical, electrical, or pressure equipment manifesting in physical damage necessitating repair.",
                            "conditions": ["Equipment must be under active maintenance contract", "Must not exceed rated operating capacity"],
                            "exclusions": ["Gradual deterioration, wear and tear, corrosion, cavitation, or buildup of scale or sludge"],
                            "required_docs": ["Mechanical engineer teardown report", "Equipment maintenance log for past 36 months", "Manufacturer replacement parts quote"],
                            "settlement_rule": "Cost to repair or replace with equipment of equal capacity and efficiency, minus $2,500 deductible."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_006",
            "title": "Commercial Mold, Rot, and Moisture Remediation Schedule",
            "document_type": "exclusion_schedule",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.3",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Fungi, Wet Rot, and Dry Rot Sublimit",
                    "description": "Strict limitations on biological contaminant remediation.",
                    "clauses": [
                        {
                            "clause_id": "15.1.1",
                            "title": "Limited Fungi and Mold Cleanup Extension",
                            "text": "The most we will pay for all loss or damage caused by fungi, wet or dry rot, or bacteria resulting from a covered water peril is $15,000 in the annual aggregate. This includes testing, remediation, tearing out, and replacement of affected partitions.",
                            "conditions": ["Mold must be the direct result of a sudden and accidental covered water pipe discharge occurring within the last 14 days"],
                            "exclusions": ["Long-term continuous seepage, chronic pipe leaks, humidity condensation, and foundation water intrusion"],
                            "required_docs": ["Certified Industrial Hygienist (CIH) spore air-quality report", "Remediation protocol estimate", "Plumber invoice proving sudden pipe rupture"],
                            "settlement_rule": "Capped at $15,000 maximum aggregate payment."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_007",
            "title": "Residential Homeowners HO-3 Policy Form",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "4.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Dwelling and Other Structures Coverage",
                    "description": "Coverage A (Dwelling) and Coverage B (Other Structures).",
                    "clauses": [
                        {
                            "clause_id": "16.1.1",
                            "title": "Coverage A - Sudden Pipe Freeze and Discharge",
                            "text": "Covers accidental discharge or overflow of water or steam from within a plumbing, heating, air conditioning, or automatic fire protective sprinkler system or household appliance. If loss is caused by freezing, coverage applies only if the insured maintained heat in the building or shut off water supply and drained systems.",
                            "conditions": ["Heat maintained at 55 degrees Fahrenheit or higher", "Water supply shut off during extended vacancy exceeding 30 days"],
                            "exclusions": ["Continuous or repeated seepage over weeks, months, or years", "Defective construction or settling"],
                            "required_docs": ["Heating utility bills for 3 months preceding freeze event", "Plumber burst pipe confirmation invoice", "Emergency water extraction dry-log"],
                            "settlement_rule": "Replacement cost of damaged drywall, flooring, and structural framing minus $1,000 policy deductible."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "PROP_POL_008",
            "title": "Property Debris Removal and Code Upgrade Endorsement",
            "document_type": "policy_wording",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.2",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Ordinance or Law Coverage",
                    "description": "Increased costs to comply with municipal building codes.",
                    "clauses": [
                        {
                            "clause_id": "17.1.1",
                            "title": "Ordinance or Law - Increased Cost of Construction",
                            "text": "We will pay up to $50,000 for the increased cost of construction incurred to comply with the minimum standards of any ordinance or law regulating the construction, repair, or demolition of buildings following a covered peril loss.",
                            "conditions": ["Building must sustain direct physical damage by covered peril exceeding 50% of structure value", "Code must be enacted prior to the date of loss"],
                            "exclusions": ["Cost to remediate hazardous environmental pollutants, asbestos, or lead paint"],
                            "required_docs": ["Official municipal building inspector code compliance mandate letter", "Architectural code compliance reconstruction estimate"],
                            "settlement_rule": "Actual incurred code upgrade expenses up to $50,000 sublimit."
                        }
                    ]
                }
            ]
        },

        # ==========================================
        # 3. HEALTH & LIFE POLICIES (6 Documents)
        # ==========================================
        {
            "document_id": "HLTH_POL_001",
            "title": "Group Comprehensive Health Benefit Plan 2024",
            "document_type": "policy_wording",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "5.1",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Inpatient Hospitalization & Surgery",
                    "description": "Hospital accommodation and surgical procedure benefits.",
                    "clauses": [
                        {
                            "clause_id": "18.1.1",
                            "title": "Inpatient Hospital Facility Services",
                            "text": "Provides 80% coverage for semi-private room accommodations, intensive care units, and general nursing care following satisfaction of the individual $1,500 annual deductible. Emergency admissions require notification within 48 hours.",
                            "conditions": ["Pre-authorization required for elective non-emergency admissions", "Services rendered at an in-network PPO participating facility"],
                            "exclusions": ["Private room surcharge unless medically necessary due to contagious isolation", "Personal comfort items (television, telephone charges)"],
                            "required_docs": ["Itemized UB-04 hospital claim form", "Physician operative notes", "Pre-authorization approval reference code"],
                            "settlement_rule": "Allowed allowable charge minus $1,500 annual deductible, paid at 80% coinsurance up to $5,000 out-of-pocket maximum."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "HLTH_POL_002",
            "title": "Critical Illness and Specific Disease Benefit Schedule",
            "document_type": "policy_wording",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "2.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Lump-Sum Critical Illness Benefits",
                    "description": "Fixed lump sum benefit payments upon certified diagnosis.",
                    "clauses": [
                        {
                            "clause_id": "19.1.1",
                            "title": "Major Heart Attack (Myocardial Infarction)",
                            "text": "Pays a 100% lump-sum benefit of $50,000 upon confirmed initial diagnosis of acute myocardial infarction with elevation of cardiac biomarkers (Troponin I/T) and characteristic new electrocardiographic (ECG) changes.",
                            "conditions": ["Insured must survive for at least 30 days following clinical diagnosis date", "Diagnosis made by a board-certified cardiologist"],
                            "exclusions": ["Silent myocardial infarction without clinical symptoms", "Myocardial damage occurring during coronary bypass surgery"],
                            "required_docs": ["Cardiologist narrative summary", "Laboratory serial troponin biomarker assay reports", "Serial ECG tracings"],
                            "settlement_rule": "Lump sum payout of $50,000 directly to named beneficiary."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "HLTH_POL_003",
            "title": "Pre-Existing Condition & Waiting Period Adjudication Manual",
            "document_type": "claims_manual",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "3.3",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Look-Back Period & Waiting Rules",
                    "description": "Adjudication guidelines for historical medical conditions.",
                    "clauses": [
                        {
                            "clause_id": "20.1.1",
                            "title": "12-Month Look-Back Period Examination",
                            "text": "A pre-existing condition is defined as any disease or illness for which medical advice, diagnosis, care, or treatment was recommended or received within the 12 months immediately prior to the effective date of enrollment.",
                            "conditions": ["Applies to non-ACA individual supplemental policies", "6-month waiting period before benefits become payable"],
                            "exclusions": ["Pregnancy and newborn care cannot be categorized as pre-existing conditions"],
                            "required_docs": ["5-year attending physician statement (APS)", "Complete pharmacy prescription dispense history", "Previous carrier certificate of creditable coverage"],
                            "settlement_rule": "Claim denial if diagnosis falls within look-back period without continuous prior creditable coverage."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "HLTH_POL_004",
            "title": "Group Accidental Death and Dismemberment (AD&D) Schedule",
            "document_type": "policy_wording",
            "coverage_category": "Life",
            "effective_date": "2024-01-01",
            "version": "1.7",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Accidental Loss Schedule",
                    "description": "Specific loss tables for trauma.",
                    "clauses": [
                        {
                            "clause_id": "21.1.1",
                            "title": "Loss of Sight and Limb Schedule",
                            "text": "Pays 100% of Principal Sum ($100,000) for accidental loss of life, both hands, both feet, or sight in both eyes. Pays 50% of Principal Sum ($50,000) for loss of one hand, one foot, or sight in one eye.",
                            "conditions": ["Loss must occur within 365 days of the traumatic accident directly and independently of all other causes"],
                            "exclusions": ["Suicide or intentionally self-inflicted injury", "Bacterial infection unless sustained through an accidental wound"],
                            "required_docs": ["Certified death certificate or attending surgeon amputation notes", "Coroner toxicology report", "Police incident report"],
                            "settlement_rule": "Principal Sum or fraction paid within 30 days of receiving verified claim proof."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "HLTH_POL_005",
            "title": "Prescription Drug Tiering and Prior Authorization Guide",
            "document_type": "claims_manual",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "4.2",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Specialty Medication Adjudication",
                    "description": "Approval criteria for Tier 4 and Tier 5 biologics.",
                    "clauses": [
                        {
                            "clause_id": "22.1.1",
                            "title": "Step Therapy and Formulary Exception",
                            "text": "Coverage for non-formulary or specialty Tier 4 medications requires documented failure of at least two preferred generic Tier 1 or preferred brand Tier 2 therapeutic alternatives within the same pharmacologic class.",
                            "conditions": ["Step therapy trial must have lasted at least 60 consecutive days per alternative medication", "Prescribed by a licensed specialist"],
                            "exclusions": ["Cosmetic dermatology medications and unapproved off-label experimental therapies"],
                            "required_docs": ["Physician letter of medical necessity", "Historical pharmacy records verifying failure/intolerance of Tier 1/2 drugs"],
                            "settlement_rule": "Co-insurance of 30% after specialty prescription deductible of $250."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "HLTH_POL_006",
            "title": "Hospital Indemnity Daily Confinement Schedule",
            "document_type": "policy_wording",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "1.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Fixed Daily Confinement Cash Benefit",
                    "description": "Direct cash indemnity for hospital stays.",
                    "clauses": [
                        {
                            "clause_id": "23.1.1",
                            "title": "ICU Daily Confinement Rider",
                            "text": "Pays $500 per day for each day the insured is confined to an Intensive Care Unit, up to a maximum of 30 days per calendar year. Paid in addition to any other primary medical coverage.",
                            "conditions": ["Admission to licensed hospital ICU for a minimum of 24 consecutive hours"],
                            "exclusions": ["Stays in rehabilitation units, sub-acute nursing facilities, or psychiatric day centers"],
                            "required_docs": ["Hospital admission and discharge record", "ICU daily progress nursing notes"],
                            "settlement_rule": "$500 per verified 24-hour ICU period."
                        }
                    ]
                }
            ]
        },

        # ==========================================
        # 4. DOCUMENTATION CHECKLISTS (5 Documents)
        # ==========================================
        {
            "document_id": "DOC_CHK_001",
            "title": "Automobile Total Loss Settlement Documentation Checklist",
            "document_type": "checklist",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "2.1",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Mandatory Total Loss Claims Files",
                    "description": "Required documents before total loss settlement check disbursement.",
                    "clauses": [
                        {
                            "clause_id": "CHK-AUTO-01",
                            "title": "Required Total Loss Claim Package",
                            "text": "The claims adjuster must receive and verify: 1) Original clean Certificate of Title with lien release; 2) Power of Attorney for Vehicle Title Transfer; 3) All sets of vehicle ignition keys; 4) Market Valuation Report from CCC/Mitchell; 5) Sworn Vehicle Condition Questionnaire; 6) Police Report (if collision occurred on public highway).",
                            "conditions": ["All documents must be signed by registered owner matching policy declarations"],
                            "exclusions": ["Settlement disbursement prohibited if title has undisclosed salvage or rebuilt branding"],
                            "required_docs": ["State Certificate of Title", "Odometer Disclosure Statement", "Lienholder Payoff Letter"],
                            "settlement_rule": "Final draft release within 48 hours of complete file verification."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "DOC_CHK_002",
            "title": "Commercial Property Structural Fire Documentation Checklist",
            "document_type": "checklist",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.9",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Fire & Smoke Loss Package",
                    "description": "Documentation required to adjudicate major commercial fire losses.",
                    "clauses": [
                        {
                            "clause_id": "CHK-PROP-01",
                            "title": "Mandatory Commercial Fire Proof of Loss Checklist",
                            "text": "Adjuster must obtain: 1) Official Municipal Fire Department Origin & Cause Report; 2) Sworn Statement in Proof of Loss executed within 60 days; 3) Structural engineering damage assessment; 4) Certified itemized inventory of destroyed business personal property with age and purchase receipts; 5) Utility cutoff confirmation from electric and gas providers.",
                            "conditions": ["Must clear internal Special Investigation Unit (SIU) arson screen"],
                            "exclusions": ["Claims with unverified origin without Fire Marshal signature"],
                            "required_docs": ["Origin & Cause Report", "Sworn Statement in Proof of Loss", "Itemized Inventory Schedule"],
                            "settlement_rule": "Advance payments up to 25% permitted for emergency shoring and board-up upon receipt of preliminary cause report."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "DOC_CHK_003",
            "title": "Water Damage and Mitigation Claims Checklist",
            "document_type": "checklist",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.5",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Water Damage Verification Protocol",
                    "description": "Checklist for sudden plumbing leaks and water extraction.",
                    "clauses": [
                        {
                            "clause_id": "CHK-PROP-02",
                            "title": "Emergency Water Mitigation File Requirements",
                            "text": "Mandatory checklist: 1) IICRC-compliant daily psychrometric dry-out logs; 2) Moisture mapping diagram showing affected square footage; 3) Thermal imaging moisture photographs; 4) Plumber burst pipe physical specimen or detailed invoice identifying exact failure location; 5) Detailed Xactimate mitigation line-item estimate.",
                            "conditions": ["Mitigation dry-out started within 48 hours of water intrusion"],
                            "exclusions": ["Invoices without daily humidity / moisture readings are capped at $2,500"],
                            "required_docs": ["Psychrometric Dry Logs", "Plumbing Repair Invoice", "Moisture Map"],
                            "settlement_rule": "Adjudicate against standard IICRC S500 extraction and dehumidification rate tables."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "DOC_CHK_004",
            "title": "Burglary, Theft, and Stolen Property Documentation Checklist",
            "document_type": "checklist",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.1",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Theft Verification Protocol",
                    "description": "Proof required for stolen property claims.",
                    "clauses": [
                        {
                            "clause_id": "CHK-PROP-03",
                            "title": "Commercial Burglary and Theft Checklist",
                            "text": "Adjuster must verify: 1) Certified Police Report filed within 24 hours of discovery with active detective case number; 2) Proof of forced entry or alarm security company breach log; 3) Proof of original ownership (purchase receipts, credit card statements, serial numbers); 4) Video surveillance footage (if available).",
                            "conditions": ["Visible marks of forcible entry into closed building required for burglary coverage"],
                            "exclusions": ["Mysterious disappearance without evidence of unlawful entry"],
                            "required_docs": ["Police Incident Report", "Ownership Receipts", "Alarm Central Station Log"],
                            "settlement_rule": "Subject to $1,500 special limit for high-value jewelry/electronics unless separately scheduled."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "DOC_CHK_005",
            "title": "Health Surgery and Major Medical Adjudication Checklist",
            "document_type": "checklist",
            "coverage_category": "Health",
            "effective_date": "2024-01-01",
            "version": "2.3",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Surgical Claim Documentation",
                    "description": "Checklist for inpatient and outpatient surgical procedures.",
                    "clauses": [
                        {
                            "clause_id": "CHK-HLTH-01",
                            "title": "Inpatient Surgical Claims Checklist",
                            "text": "Reviewers must verify: 1) CMS-1500 / UB-04 standardized billing forms with ICD-10 and CPT coding; 2) Pre-operative medical necessity clinical notes; 3) Detailed Surgeon Operative Report; 4) Anesthesia billing record; 5) Pathology laboratory report (if tissue resected).",
                            "conditions": ["CPT codes must match approved pre-authorization certificate"],
                            "exclusions": ["Unbundling of surgical codes (rebundled using National Correct Coding Initiative guidelines)"],
                            "required_docs": ["Operative Report", "UB-04 Claim Form", "Pathology Report"],
                            "settlement_rule": "Contracted allowable rate for primary CPT, 50% for secondary concurrent procedure."
                        }
                    ]
                }
            ]
        },

        # ==========================================
        # 5. SETTLEMENT RULES (5 Documents)
        # ==========================================
        {
            "document_id": "SET_RULE_001",
            "title": "Automobile Depreciation and Actual Cash Value (ACV) Rulebook",
            "document_type": "settlement_rules",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "3.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "ACV Calculation Methodology",
                    "description": "Formulas for vehicle depreciation and actual cash value.",
                    "clauses": [
                        {
                            "clause_id": "SET-AUTO-01",
                            "title": "Vehicle Depreciation and Mileage Adjustment Schedule",
                            "text": "Actual Cash Value is determined by taking the Base Market Value of 3 local comparable vehicles and adjusting for: 1) Mileage deduction of $0.15 per mile above standard 12,000 miles/year baseline; 2) Prior unrepaired body damage deductions; 3) Refurbishment credit for documented new tires/brakes installed within 90 days (up to $500).",
                            "conditions": ["Comparable vehicles must be within 100-mile geographic radius of garaging zip code"],
                            "exclusions": ["NADA or KBB retail values cannot substitute for local dealer market quotes"],
                            "required_docs": ["Comparable Market Valuation Sheet", "Pre-accident Odometer Certificate", "Recent Repair Invoices"],
                            "settlement_rule": "ACV = Average of 3 Comparables +/- Mileage Adjustment - Prior Damage + Refurbishment Credit."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "SET_RULE_002",
            "title": "Property Replacement Cost Value (RCV) Holdback Guidelines",
            "document_type": "settlement_rules",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "2.4",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Depreciation Holdback Release Protocol",
                    "description": "Rules for paying ACV initially and releasing recoverable depreciation upon completion.",
                    "clauses": [
                        {
                            "clause_id": "SET-PROP-01",
                            "title": "Two-Stage RCV Settlement Calculation",
                            "text": "Stage 1: Insurer pays Actual Cash Value (Estimated Replacement Cost minus Depreciation minus Policy Deductible). Stage 2: Recoverable depreciation holdback is disbursed only after insured provides proof that repairs are fully completed within 180 days of loss.",
                            "conditions": ["Completed repairs must match adjuster scope of work", "Claimant must incur actual out-of-pocket cost exceeding ACV payout"],
                            "exclusions": ["If insured elects not to repair or replace, settlement is final on ACV basis with no holdback release"],
                            "required_docs": ["Contractor Final Certificate of Completion", "Paid Invoices and Cancelled Checks", "Post-repair photos"],
                            "settlement_rule": "Holdback Payout = Actual Incurred Repair Cost - ACV Initial Payment (not to exceed original RCV estimate)."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "SET_RULE_003",
            "title": "Property Coinsurance Penalty and Deductible Sequence Rulebook",
            "document_type": "settlement_rules",
            "coverage_category": "Property",
            "effective_date": "2024-01-01",
            "version": "1.8",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Coinsurance Formula & Sequence of Application",
                    "description": "Calculation rules when property is underinsured.",
                    "clauses": [
                        {
                            "clause_id": "SET-PROP-02",
                            "title": "Coinsurance Penalty Formula",
                            "text": "If building is insured for less than the agreed Coinsurance Percentage (typically 80%) of full replacement cost at the time of loss, settlement is adjusted via: Settlement = (Did / Should) * Loss - Deductible, where 'Did' is Policy Limit and 'Should' is Coinsurance % * Actual Replacement Value.",
                            "conditions": ["Applies to partial losses on building and personal property schedules"],
                            "exclusions": ["Total losses pay full policy limit regardless of coinsurance formula"],
                            "required_docs": ["Certified Pre-Loss Replacement Appraisal", "Adjuster Structural Loss Estimate"],
                            "settlement_rule": "Calculate (Limit / [0.80 * Value]) * Loss Amount, then subtract Policy Deductible."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "SET_RULE_004",
            "title": "Vehicle Salvage Retention and Title Branding Procedures",
            "document_type": "settlement_rules",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "2.0",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Insured Owner-Retained Salvage Calculations",
                    "description": "Formula applied when insured elects to keep total loss vehicle.",
                    "clauses": [
                        {
                            "clause_id": "SET-AUTO-02",
                            "title": "Salvage Deduction and State Reporting",
                            "text": "If the insured elects owner retention of a total loss vehicle, the payout is: Net Settlement = ACV minus Policy Deductible minus Certified Copart/IAAI Salvage Auction Bid (typically 20-30% of ACV). Insurer will notify state DMV to issue Salvage Brand Title.",
                            "conditions": ["Owner-retained salvage permitted only if state law permits salvage retention on vehicles of that model year"],
                            "exclusions": ["Flood vehicles with submerged electronic modules are non-rebuildable parts-only in select jurisdictions"],
                            "required_docs": ["Owner Retention Request Form", "Certified Salvage Bid from contracted salvage vendor"],
                            "settlement_rule": "Deduct salvage bid from ACV settlement."
                        }
                    ]
                }
            ]
        },
        {
            "document_id": "SET_RULE_005",
            "title": "Betterment and Wear-and-Tear Component Schedule",
            "document_type": "settlement_rules",
            "coverage_category": "Auto",
            "effective_date": "2024-01-01",
            "version": "1.3",
            "sections": [
                {
                    "section_id": "SEC_01",
                    "title": "Automotive Betterment Deduction Schedule",
                    "description": "Standard deductions applied when replacing wear parts with new parts during collision repair.",
                    "clauses": [
                        {
                            "clause_id": "SET-AUTO-03",
                            "title": "Wear-Item Betterment Percentage Table",
                            "text": "When collision repairs require replacement of parts subject to normal pre-accident wear, betterment deductions apply to the cost of the new part: Tires (10% per 1/32 inch tread worn); Batteries (25% per year of age); Exhaust Mufflers (20% per year of age); Suspension Struts (15% per 20,000 miles).",
                            "conditions": ["Deduction applies only to the retail price of the replacement part, not to labor hours"],
                            "exclusions": ["No betterment applied if replacement part is of like kind and quality (LKQ used part) matching pre-loss condition"],
                            "required_docs": ["Tread depth gauge photo", "Battery manufacture date stamp photo"],
                            "settlement_rule": "Part Retail Cost * (1 - Betterment Percentage) + 100% Labor Cost."
                        }
                    ]
                }
            ]
        }
    ]
    return docs


def main():
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)
    docs = create_sample_documents()
    
    print(f"Generating {len(docs)} synthetic policy documents in {CORPUS_DIR}...")
    
    for doc in docs:
        doc_id = doc["document_id"]
        file_path = CORPUS_DIR / f"{doc_id}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=2)
            
    # Also write a summary inventory
    inventory_path = CORPUS_DIR / "corpus_inventory.json"
    inventory = [
        {
            "document_id": d["document_id"],
            "title": d["title"],
            "document_type": d["document_type"],
            "coverage_category": d["coverage_category"],
            "total_sections": len(d["sections"]),
            "total_clauses": sum(len(s["clauses"]) for s in d["sections"])
        }
        for d in docs
    ]
    with open(inventory_path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2)
        
    print(f"[SUCCESS] Created {len(docs)} structured synthetic documents with {sum(item['total_clauses'] for item in inventory)} clauses.")


if __name__ == "__main__":
    main()
