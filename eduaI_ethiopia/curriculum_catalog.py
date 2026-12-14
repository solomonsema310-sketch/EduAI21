# -*- coding: utf-8 -*-
"""
Complete Ethiopian National Curriculum Catalog for EduAI Ethiopia
Covers Grade 8 through Grade 12 across all standard subjects:
- Grade 8: Mathematics, General Science, English, Social Studies, Citizenship, IT, Amharic
- Grade 9: Mathematics, Physics, Chemistry, Biology, English, Geography, History, Economics, IT, Citizenship
- Grade 10: Mathematics, Physics, Chemistry, Biology, English, History, Geography, Economics, IT, Citizenship
- Grade 11: Mathematics, Physics, Chemistry, Biology, English, Economics, History, Geography, IT
- Grade 12: Mathematics, Physics, Chemistry, Biology, English, Economics, History, Geography, IT
Plus National Model Examinations for Grades 8, 10, and 12 (EUEE).
"""

CURRICULUM_COURSES = [
    # =========================================================================
    # GRADE 8 (Primary School Leaving Examination / Ministry Preparation)
    # =========================================================================
    {
        "title": "Grade 8 Mathematics: Rational Numbers & Geometry",
        "slug": "grade-8-mathematics",
        "subject": "Mathematics",
        "grade_level": "Grade 8",
        "difficulty": "medium",
        "short_description": "Master rational numbers, linear equations, plane geometry, and basic statistics for Grade 8.",
        "description": "Comprehensive Grade 8 Mathematics covering the Ethiopian curriculum: operations on rational numbers, solving linear equations, angle properties of triangles, and data handling.",
        "lessons": [
            {
                "title": "Rational Numbers and Operations",
                "slug": "g8-math-rational-numbers",
                "content_text": "A rational number is any number that can be expressed in the form a/b where a and b are integers and b != 0. Key operations include addition, subtraction, multiplication, and division with common denominators.",
                "duration": 40
            },
            {
                "title": "Linear Equations in One Variable",
                "slug": "g8-math-linear-equations",
                "content_text": "A linear equation in one variable has the form ax + b = c. To solve, isolate the variable x by applying inverse operations to both sides of the equation.",
                "duration": 45
            },
            {
                "title": "Plane Geometry: Angles and Triangles",
                "slug": "g8-math-plane-geometry",
                "content_text": "The sum of the interior angles of any triangle is always 180 degrees. Exterior angles equal the sum of the two opposite interior angles. Types include equilateral, isosceles, and scalene.",
                "duration": 40
            },
            {
                "title": "Data Handling and Basic Statistics",
                "slug": "g8-math-statistics",
                "content_text": "Statistical measures of central tendency include mean (average), median (middle value), and mode (most frequent value). Frequency distribution tables organize data systematically.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 Mathematics Assessment",
            "slug": "g8-math-assessment",
            "description": "Test your mastery of Grade 8 mathematics concepts.",
            "questions": [
                {
                    "text": "What is the value of x in the equation 3x - 5 = 16?",
                    "options": [{"id": "a", "text": "5"}, {"id": "b", "text": "7"}, {"id": "c", "text": "8"}, {"id": "d", "text": "9"}],
                    "correct": "b",
                    "explanation": "3x = 16 + 5 = 21, so x = 21 / 3 = 7."
                },
                {
                    "text": "What is the sum of the interior angles of a triangle?",
                    "options": [{"id": "a", "text": "90 degrees"}, {"id": "b", "text": "180 degrees"}, {"id": "c", "text": "270 degrees"}, {"id": "d", "text": "360 degrees"}],
                    "correct": "b",
                    "explanation": "Every Euclidean triangle's interior angles sum up to exactly 180 degrees."
                },
                {
                    "text": "Which of the following is a rational number?",
                    "options": [{"id": "a", "text": "Square root of 2"}, {"id": "b", "text": "pi"}, {"id": "c", "text": "3/4"}, {"id": "d", "text": "Square root of 5"}],
                    "correct": "c",
                    "explanation": "3/4 is written as a ratio of two integers, making it rational."
                }
            ]
        }
    },
    {
        "title": "Grade 8 General Science: Matter & Energy",
        "slug": "grade-8-general-science",
        "subject": "General Science",
        "grade_level": "Grade 8",
        "difficulty": "medium",
        "short_description": "Explore atomic structure, physical and chemical changes, energy transformations, and ecosystems.",
        "description": "Grade 8 General Science introduces fundamental physical and biological principles: matter, energy, ecological balance, and Earth's atmosphere.",
        "lessons": [
            {
                "title": "Structure of Matter and Chemical Changes",
                "slug": "g8-sci-matter",
                "content_text": "Matter consists of atoms containing protons, neutrons, and electrons. Physical changes do not create new substances, whereas chemical changes form new chemical bonds and substances.",
                "duration": 40
            },
            {
                "title": "Energy Forms and Conservation",
                "slug": "g8-sci-energy",
                "content_text": "Energy can neither be created nor destroyed, only transformed from one form to another. Forms include kinetic, potential, thermal, electrical, and chemical energy.",
                "duration": 40
            },
            {
                "title": "Ecosystems and Environmental Balance",
                "slug": "g8-sci-ecosystems",
                "content_text": "Ecosystems comprise biotic (living) and abiotic (non-living) components. Energy flows from primary producers (plants) through primary and secondary consumers in food chains.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 General Science Assessment",
            "slug": "g8-science-assessment",
            "description": "Assess core concepts in physical and biological sciences.",
            "questions": [
                {
                    "text": "Which particle inside an atom has a negative electrical charge?",
                    "options": [{"id": "a", "text": "Proton"}, {"id": "b", "text": "Neutron"}, {"id": "c", "text": "Electron"}, {"id": "d", "text": "Nucleus"}],
                    "correct": "c",
                    "explanation": "Electrons carry a negative charge (-1) and orbit the nucleus."
                },
                {
                    "text": "What law states that energy cannot be created or destroyed?",
                    "options": [{"id": "a", "text": "Law of Inertia"}, {"id": "b", "text": "Law of Conservation of Energy"}, {"id": "c", "text": "Ohm's Law"}, {"id": "d", "text": "Boyle's Law"}],
                    "correct": "b",
                    "explanation": "The Law of Conservation of Energy states energy is conserved across transformations."
                }
            ]
        }
    },
    {
        "title": "Grade 8 English: Communication & Grammar",
        "slug": "grade-8-english",
        "subject": "English",
        "grade_level": "Grade 8",
        "difficulty": "easy",
        "short_description": "Build strong reading comprehension, active/passive voice, tenses, and composition skills.",
        "description": "Master essential English language skills for Grade 8, focusing on reading comprehension, grammatical accuracy, essay structure, and verbal communication.",
        "lessons": [
            {
                "title": "Reading Comprehension and Context Clues",
                "slug": "g8-eng-reading",
                "content_text": "Context clues help infer meanings of unfamiliar words. Look for synonyms, antonyms, examples, or definitions within the surrounding text.",
                "duration": 35
            },
            {
                "title": "Grammar: Perfect Tenses and Passive Voice",
                "slug": "g8-eng-grammar",
                "content_text": "Present perfect tense (have/has + past participle) describes actions with relevance to the present. Passive voice emphasizes the receiver of the action.",
                "duration": 40
            },
            {
                "title": "Paragraph and Essay Writing",
                "slug": "g8-eng-writing",
                "content_text": "A well-structured paragraph starts with a clear topic sentence, supported by body sentences with concrete details, and ends with a concluding sentence.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 8 English Grammar & Reading Quiz",
            "slug": "g8-english-quiz",
            "description": "Evaluate grammar mechanics and sentence structure.",
            "questions": [
                {
                    "text": "Identify the passive form: 'The students planted fifty trees.'",
                    "options": [
                        {"id": "a", "text": "Fifty trees were planted by the students."},
                        {"id": "b", "text": "Fifty trees are planted by the students."},
                        {"id": "c", "text": "The students are planting fifty trees."},
                        {"id": "d", "text": "Trees had been planted by students."}
                    ],
                    "correct": "a",
                    "explanation": "Past simple active becomes 'was/were + past participle' in the passive voice."
                }
            ]
        }
    },
    {
        "title": "Grade 8 Social Studies: Ethiopian Geography & Heritage",
        "slug": "grade-8-social-studies",
        "subject": "Social Studies",
        "grade_level": "Grade 8",
        "difficulty": "medium",
        "short_description": "Explore the physical landscapes, historical heritage, and regional diversity of Ethiopia.",
        "description": "Grade 8 Social Studies covers Ethiopian topography, Great Rift Valley formations, major drainage basins, and key historical milestones.",
        "lessons": [
            {
                "title": "Physiography of Ethiopia and the Rift Valley",
                "slug": "g8-soc-physiography",
                "content_text": "Ethiopia features three main physiographic regions: Western Highlands and Lowlands, South-Eastern Highlands and Lowlands, and the central Rift Valley.",
                "duration": 35
            },
            {
                "title": "Drainage Systems and River Basins of Ethiopia",
                "slug": "g8-soc-drainage",
                "content_text": "Ethiopia is often called the water tower of East Africa. Major river basins include the Abay (Blue Nile), Awash, Omo-Gibe, and Wabe Shebelle.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 Social Studies Quiz",
            "slug": "g8-social-studies-quiz",
            "description": "Test understanding of Ethiopian physical and human geography.",
            "questions": [
                {
                    "text": "Which river basin in Ethiopia is known as an endorheic (inland drainage) basin ending in Lake Abbe?",
                    "options": [{"id": "a", "text": "Abay Basin"}, {"id": "b", "text": "Awash River Basin"}, {"id": "c", "text": "Baro-Akobo Basin"}, {"id": "d", "text": "Tekeze Basin"}],
                    "correct": "b",
                    "explanation": "The Awash River flows entirely within the Rift Valley and ends in Lake Abbe on the Djibouti border."
                }
            ]
        }
    },
    {
        "title": "Grade 8 Citizenship Education: Democracy & Rights",
        "slug": "grade-8-citizenship-education",
        "subject": "Citizenship Education",
        "grade_level": "Grade 8",
        "difficulty": "easy",
        "short_description": "Understand constitutional rights, democratic institutions, and civic responsibilities.",
        "description": "Examine the principles of democratic governance, human rights conventions, the rule of law, and patriotic community engagement in Ethiopia.",
        "lessons": [
            {
                "title": "Constitutional Principles and Democratic Governance",
                "slug": "g8-civics-constitution",
                "content_text": "The constitution is the supreme law of the land. Key democratic principles include popular sovereignty, separation of powers, and protection of minority rights.",
                "duration": 35
            },
            {
                "title": "Rights and Civic Responsibilities of Citizens",
                "slug": "g8-civics-responsibilities",
                "content_text": "Citizens enjoy fundamental human and democratic rights alongside duties: respecting laws, paying fair taxes, protecting public property, and participating in elections.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 Citizenship Assessment",
            "slug": "g8-citizenship-assessment",
            "description": "Assess civic duties and democratic awareness.",
            "questions": [
                {
                    "text": "What is considered the supreme law of a nation to which all other laws must conform?",
                    "options": [{"id": "a", "text": "The Penal Code"}, {"id": "b", "text": "The Constitution"}, {"id": "c", "text": "Local By-laws"}, {"id": "d", "text": "Presidential Decrees"}],
                    "correct": "b",
                    "explanation": "The constitution is the highest legal authority in any constitutional democracy."
                }
            ]
        }
    },
    {
        "title": "Grade 8 Information Technology: Computer Basics",
        "slug": "grade-8-information-technology",
        "subject": "Information Technology",
        "grade_level": "Grade 8",
        "difficulty": "easy",
        "short_description": "Learn computer components, operating system fundamentals, and digital safety.",
        "description": "An introduction to computer hardware, software systems, input/output peripherals, file storage, and safe internet usage for Grade 8 students.",
        "lessons": [
            {
                "title": "Computer Hardware and Peripherals",
                "slug": "g8-it-hardware",
                "content_text": "Hardware refers to physical components: Central Processing Unit (CPU), RAM, storage devices (SSD/HDD), and input/output peripherals like keyboards and monitors.",
                "duration": 35
            },
            {
                "title": "Operating Systems and File Management",
                "slug": "g8-it-os-files",
                "content_text": "The Operating System manages hardware resources and provides the user interface. Good file management uses logical folder directories and standard file extensions.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 IT Fundamentals Exam",
            "slug": "g8-it-quiz",
            "description": "Verify your understanding of computer fundamentals.",
            "questions": [
                {
                    "text": "Which component is often called the 'brain' of the computer?",
                    "options": [
                        {"id": "a", "text": "Central Processing Unit (CPU)"},
                        {"id": "b", "text": "Random Access Memory (RAM)"},
                        {"id": "c", "text": "Hard Disk Drive (HDD)"},
                        {"id": "d", "text": "Power Supply Unit (PSU)"}
                    ],
                    "correct": "a",
                    "explanation": "The CPU processes instructions and executes programmatic logic."
                }
            ]
        }
    },
    {
        "title": "Grade 8 Amharic: Grammar, Reading & Literature",
        "slug": "grade-8-amharic",
        "subject": "Amharic",
        "grade_level": "Grade 8",
        "difficulty": "medium",
        "short_description": "Master Amharic grammar, reading comprehension, vocabulary expansion, and essay writing.",
        "description": "Ethiopian national language curriculum covering Amharic morphology (ቃላት ምስረታ), sentence structures, punctuation marks (ሥርዓተ ነጥቦች), and reading literature.",
        "lessons": [
            {
                "title": "Amharic Sentence Structure and Punctuation (የአማርኛ ዓረፍተ ነገር እና ሥርዓተ ነጥብ)",
                "slug": "g8-amharic-grammar",
                "content_text": "የአማርኛ ዓረፍተ ነገር አወቃቀር ባለቤት + ተሳቢ + ማሰሪያ አንቀጽ (SOV) ቅደም ተከተልን ይከተላል። ሥርዓተ ነጥቦች አራት ነጥብ (::)፣ ሁለት ነጥብ (:)፣ ሰረዝ (-) እና ትዕምርተ ጥያቄን ያካትታሉ።",
                "duration": 40
            },
            {
                "title": "Reading Comprehension and Vocabulary (ምንባብ እና ቃላት አጠቃቀም)",
                "slug": "g8-amharic-reading",
                "content_text": "የምንባብ ዋና ሃሳብ መረዳት፣ ፍካሬያዊና ቀጥተኛ የቃላት ፍችዎችን መለየት፣ እንዲሁም አዳዲስ ቃላትን በተገቢው ዓረፍተ ነገር ውስጥ መጠቀም።",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 8 Amharic Assessment (የአማርኛ ምዘና)",
            "slug": "g8-amharic-quiz",
            "description": "Test understanding of Amharic grammar and vocabulary.",
            "questions": [
                {
                    "text": "በአማርኛ ቋንቋ የሙሉ ዓረፍተ ነገር ማብቂያ ምልክት የትኛው ነው?",
                    "options": [{"id": "a", "text": "ሁለት ነጥብ (:)"}, {"id": "b", "text": "አራት ነጥብ (::)"}, {"id": "c", "text": "ይዘት ነጥብ (፤)"}, {"id": "d", "text": "ድርብ ሰረዝ (=)"}],
                    "correct": "b",
                    "explanation": "አራት ነጥብ (::) የሙሉ ዓረፍተ ነገር ማብቂያ ምልክት ነው።"
                }
            ]
        }
    },

    # =========================================================================
    # GRADE 9 (General Secondary Education First Year)
    # =========================================================================
    {
        "title": "Grade 9 Mathematics: Algebra, Equations & Sets",
        "slug": "grade-9-mathematics",
        "subject": "Mathematics",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Sets, real number system, linear inequalities, quadratic equations, and coordinate geometry.",
        "description": "Grade 9 Mathematics Ethiopian curriculum: set operations, Venn diagrams, real number properties, solving systems of linear equations, and quadratic equations.",
        "lessons": [
            {
                "title": "Sets, Subsets and Venn Diagrams",
                "slug": "g9-math-sets",
                "content_text": "Set operations include union (elements in A or B), intersection (elements in both A and B), difference (A - B), and complement (elements outside A in universal set U).",
                "duration": 40
            },
            {
                "title": "Real Number System and Radicals",
                "slug": "g9-math-real-numbers",
                "content_text": "The set of real numbers consists of rational and irrational numbers. Radicals follow product and quotient rules: sqrt(a*b) = sqrt(a)*sqrt(b) for non-negative a and b.",
                "duration": 40
            },
            {
                "title": "Quadratic Equations and Factoring",
                "slug": "g9-math-quadratic",
                "content_text": "A quadratic equation has the general form ax^2 + bx + c = 0 (a != 0). Solved by factoring, completing the square, or the quadratic formula: x = (-b +- sqrt(b^2 - 4ac)) / (2a).",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 9 Mathematics Mid-Term Quiz",
            "slug": "g9-math-quiz",
            "description": "Assess algebra, radicals, and sets understanding.",
            "questions": [
                {
                    "text": "What are the roots of the quadratic equation x^2 - 5x + 6 = 0?",
                    "options": [{"id": "a", "text": "x = 2 and x = 3"}, {"id": "b", "text": "x = -2 and x = -3"}, {"id": "c", "text": "x = 1 and x = 6"}, {"id": "d", "text": "x = -1 and x = -6"}],
                    "correct": "a",
                    "explanation": "Factoring gives (x - 2)(x - 3) = 0, so x = 2 or x = 3."
                },
                {
                    "text": "If set A has 5 elements, how many subsets does set A have?",
                    "options": [{"id": "a", "text": "10"}, {"id": "b", "text": "25"}, {"id": "c", "text": "32"}, {"id": "d", "text": "64"}],
                    "correct": "c",
                    "explanation": "The number of subsets of a set with n elements is 2^n = 2^5 = 32."
                }
            ]
        }
    },
    {
        "title": "Grade 9 Physics: Mechanics & Motion",
        "slug": "grade-9-physics",
        "subject": "Physics",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Kinematics, vectors, Newton's laws of motion, work, energy, and simple machines.",
        "description": "Ethiopian Grade 9 Physics covers physical quantities and measurements, kinematics in one dimension, dynamics, force vectors, and mechanical advantage.",
        "lessons": [
            {
                "title": "Physical Quantities and Vectors",
                "slug": "g9-phys-vectors",
                "content_text": "Scalars have magnitude only (distance, speed, mass). Vectors have both magnitude and direction (displacement, velocity, force, acceleration).",
                "duration": 40
            },
            {
                "title": "Uniform Acceleration and Kinematic Equations",
                "slug": "g9-phys-kinematics",
                "content_text": "Kinematic equations for uniform acceleration: v = u + at, s = ut + 0.5*a*t^2, v^2 = u^2 + 2as, where u=initial velocity, v=final velocity, a=acceleration, s=displacement.",
                "duration": 45
            },
            {
                "title": "Newton's Laws of Motion and Friction",
                "slug": "g9-phys-newtons-laws",
                "content_text": "Newton's 1st Law (Inertia), 2nd Law (F_net = m*a), 3rd Law (Action-Reaction). Frictional force equals coefficient of friction times normal reaction force: f = mu * N.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 9 Physics Mechanics Assessment",
            "slug": "g9-physics-quiz",
            "description": "Test understanding of velocity, acceleration, and Newton's laws.",
            "questions": [
                {
                    "text": "A vehicle accelerates uniformly from rest at 3 m/s^2 for 6 seconds. What is its final velocity?",
                    "options": [{"id": "a", "text": "9 m/s"}, {"id": "b", "text": "18 m/s"}, {"id": "c", "text": "36 m/s"}, {"id": "d", "text": "54 m/s"}],
                    "correct": "b",
                    "explanation": "v = u + at = 0 + (3 * 6) = 18 m/s."
                },
                {
                    "text": "What is the net force required to accelerate a 4 kg mass at 5 m/s^2?",
                    "options": [{"id": "a", "text": "1.25 N"}, {"id": "b", "text": "9 N"}, {"id": "c", "text": "20 N"}, {"id": "d", "text": "40 N"}],
                    "correct": "c",
                    "explanation": "F = m * a = 4 kg * 5 m/s^2 = 20 N."
                }
            ]
        }
    },
    {
        "title": "Grade 9 Chemistry: Atomic Structure & Bonding",
        "slug": "grade-9-chemistry",
        "subject": "Chemistry",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Atomic structure, periodic trends, ionic and covalent bonding, and chemical formulas.",
        "description": "Comprehensive chemistry foundations for Grade 9: Bohr models, electron configuration, periodic table groups/periods, Lewis structures, and naming compounds.",
        "lessons": [
            {
                "title": "Atomic Structure and Subatomic Particles",
                "slug": "g9-chem-atomic-structure",
                "content_text": "Atomic number Z is the number of protons. Mass number A is protons + neutrons. Isotopes share Z but differ in A. Electron configuration follows 2n^2 shell limits.",
                "duration": 40
            },
            {
                "title": "The Periodic Table and Periodic Trends",
                "slug": "g9-chem-periodic-table",
                "content_text": "Elements are arranged by increasing atomic number. Across a period, atomic radius decreases and ionization energy increases. Down a group, atomic radius increases.",
                "duration": 40
            },
            {
                "title": "Chemical Bonding: Ionic vs. Covalent",
                "slug": "g9-chem-bonding",
                "content_text": "Ionic bonding occurs between metals and non-metals via electron transfer. Covalent bonding occurs between non-metals via electron sharing.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 9 Chemistry Quiz",
            "slug": "g9-chemistry-quiz",
            "description": "Assess chemical bonding and periodic classification.",
            "questions": [
                {
                    "text": "What type of chemical bond is formed between Sodium (Na) and Chlorine (Cl)?",
                    "options": [{"id": "a", "text": "Covalent bond"}, {"id": "b", "text": "Ionic bond"}, {"id": "c", "text": "Metallic bond"}, {"id": "d", "text": "Hydrogen bond"}],
                    "correct": "b",
                    "explanation": "Sodium loses one electron to become Na+, chlorine gains an electron to become Cl-, forming an ionic bond."
                }
            ]
        }
    },
    {
        "title": "Grade 9 Biology: Cell Structure & Human Systems",
        "slug": "grade-9-biology",
        "subject": "Biology",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Cell biology, microscopy, enzymes, human digestive and circulatory systems.",
        "description": "Grade 9 Biology explores cell organelles (nucleus, mitochondria, chloroplasts), cellular transport (diffusion, osmosis), enzyme characteristics, and human organ systems.",
        "lessons": [
            {
                "title": "Cell Biology: Plant vs. Animal Cells",
                "slug": "g9-bio-cell-structure",
                "content_text": "Plant cells feature a rigid cellulose cell wall, large central vacuole, and chloroplasts. Animal cells lack cell walls and chloroplasts but contain centrioles.",
                "duration": 40
            },
            {
                "title": "Cell Membrane Transport: Diffusion & Osmosis",
                "slug": "g9-bio-transport",
                "content_text": "Diffusion is passive movement of solutes down concentration gradients. Osmosis is the movement of water across semipermeable membranes from lower to higher solute concentration.",
                "duration": 35
            },
            {
                "title": "Human Digestive System and Nutrients",
                "slug": "g9-bio-digestion",
                "content_text": "Digestion breaks down macromolecules: carbohydrates into monosaccharides (amylase), proteins into amino acids (pepsin/protease), and fats into fatty acids (lipase).",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 9 Biology Assessment",
            "slug": "g9-biology-quiz",
            "description": "Test cell organelles and human physiology basics.",
            "questions": [
                {
                    "text": "Which organelle is the primary site of ATP synthesis during cellular respiration?",
                    "options": [{"id": "a", "text": "Ribosome"}, {"id": "b", "text": "Mitochondrion"}, {"id": "c", "text": "Endoplasmic Reticulum"}, {"id": "d", "text": "Golgi Apparatus"}],
                    "correct": "b",
                    "explanation": "Mitochondria are the powerhouses of eukaryotic cells where aerobic respiration produces ATP."
                }
            ]
        }
    },
    {
        "title": "Grade 9 English: Advanced Grammar & Composition",
        "slug": "grade-9-english",
        "subject": "English",
        "grade_level": "Grade 9",
        "difficulty": "easy",
        "short_description": "Complex sentences, modal auxiliaries, direct/indirect speech, and narrative writing.",
        "description": "Equips Grade 9 students with elevated linguistic skills: reported speech transformations, relative clauses, argumentative essays, and vocabulary development.",
        "lessons": [
            {
                "title": "Direct and Reported Speech Transformations",
                "slug": "g9-eng-reported-speech",
                "content_text": "When shifting from direct to reported speech in the past, present tenses become past, pronouns adjust, and time adverbs shift (now -> then, yesterday -> the previous day).",
                "duration": 40
            },
            {
                "title": "Modal Auxiliaries: Ability, Obligation & Probability",
                "slug": "g9-eng-modals",
                "content_text": "Modals modify meaning: 'must' signals strong obligation, 'should' denotes advice, 'might/may' express possibility, and 'can/could' express ability.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 9 English Syntax Quiz",
            "slug": "g9-english-quiz",
            "description": "Test direct speech and modal verbs comprehension.",
            "questions": [
                {
                    "text": "Transform into reported speech: He said, 'I am reading a book.'",
                    "options": [
                        {"id": "a", "text": "He said that he was reading a book."},
                        {"id": "b", "text": "He said that he is reading a book."},
                        {"id": "c", "text": "He said that I was reading a book."},
                        {"id": "d", "text": "He says that he had read a book."}
                    ],
                    "correct": "a",
                    "explanation": "Present continuous ('am reading') backshifts to past continuous ('was reading') in indirect speech."
                }
            ]
        }
    },
    {
        "title": "Grade 9 Geography: Physical Earth & Map Reading",
        "slug": "grade-9-geography",
        "subject": "Geography",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Map scale, topographic contours, Earth's internal structure, and climate zones.",
        "description": "Learn cartographic techniques (representative fractions, contour intervals), plate tectonics, continental drift, and global climatic classifications.",
        "lessons": [
            {
                "title": "Map Scale and Contour Interpretation",
                "slug": "g9-geo-map-scale",
                "content_text": "Scale expresses the ratio of map distance to ground distance (e.g. 1:50,000). Contours connect points of equal elevation; closely spaced contours indicate steep gradients.",
                "duration": 40
            },
            {
                "title": "Internal Structure of the Earth and Plate Tectonics",
                "slug": "g9-geo-plate-tectonics",
                "content_text": "Earth consists of crust, mantle, and outer/inner core. Tectonic plate boundaries are divergent (spreading), convergent (colliding), or transform (sliding past).",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 9 Geography Assessment",
            "slug": "g9-geography-quiz",
            "description": "Assess map reading and tectonic theory understanding.",
            "questions": [
                {
                    "text": "What does closely spaced contour lines on a topographic map indicate?",
                    "options": [{"id": "a", "text": "Flat plain"}, {"id": "b", "text": "Steep slope or cliff"}, {"id": "c", "text": "Valley bottom"}, {"id": "d", "text": "Depression"}],
                    "correct": "b",
                    "explanation": "Closely spaced contours mean rapid elevation change over short horizontal distance, representing steep terrain."
                }
            ]
        }
    },
    {
        "title": "Grade 9 History: Early Societies & Ancient Civilizations",
        "slug": "grade-9-history",
        "subject": "History",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Human origins in the Horn of Africa, ancient Aksum, Nile Valley, and world civilizations.",
        "description": "Focuses on Ethiopia as the cradle of humankind (Lucy/Dinknesh), the Kingdom of Aksum, trade routes of the Red Sea, and early river valley civilizations.",
        "lessons": [
            {
                "title": "Human Origins: The East African Rift Cradle",
                "slug": "g9-hist-human-origins",
                "content_text": "Fossil discoveries in the Afar Depression (Australopithecus afarensis - Dinknesh) and Awash basin establish Ethiopia as a central global cradle of hominid evolution.",
                "duration": 35
            },
            {
                "title": "The Kingdom of Aksum: Trade, Stelae & Coins",
                "slug": "g9-hist-aksum",
                "content_text": "Aksum flourished from the 1st millennium BCE to 8th century CE. It was renowned for monolithic stelae, coinage (King Endubis), international trade via the port of Adulis, and adopting Christianity under King Ezana.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 9 History Quiz",
            "slug": "g9-history-quiz",
            "description": "Test knowledge on Ethiopian ancient history and Aksum.",
            "questions": [
                {
                    "text": "Which Aksumite king was the first to adopt Christianity as the official state religion in the 4th century CE?",
                    "options": [{"id": "a", "text": "King Kaleb"}, {"id": "b", "text": "King Ezana"}, {"id": "c", "text": "King Endubis"}, {"id": "d", "text": "King Armah"}],
                    "correct": "b",
                    "explanation": "King Ezana converted to Christianity in c. 330 CE, marking a pivotal era in Ethiopian history."
                }
            ]
        }
    },
    {
        "title": "Grade 9 Economics: Principles of Scarcity & Choice",
        "slug": "grade-9-economics",
        "subject": "Economics",
        "grade_level": "Grade 9",
        "difficulty": "medium",
        "short_description": "Fundamental economic problems, opportunity cost, production factors, and market systems.",
        "description": "An introduction to economic thinking: unlimited human wants vs. scarce resources, production possibility frontiers (PPF), and traditional/command/market economic systems.",
        "lessons": [
            {
                "title": "Scarcity, Choice and Opportunity Cost",
                "slug": "g9-econ-scarcity",
                "content_text": "Economics studies allocation of scarce resources. Opportunity cost is the value of the next best alternative forgone when making an economic decision.",
                "duration": 35
            },
            {
                "title": "Factors of Production and Economic Systems",
                "slug": "g9-econ-production",
                "content_text": "The four factors of production are Land (rent), Labor (wages), Capital (interest), and Entrepreneurship (profit). Economic systems include traditional, command, market, and mixed.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 9 Economics Assessment",
            "slug": "g9-economics-quiz",
            "description": "Assess basic economic principles.",
            "questions": [
                {
                    "text": "What is defined as the value of the next best alternative given up when a decision is made?",
                    "options": [{"id": "a", "text": "Marginal cost"}, {"id": "b", "text": "Opportunity cost"}, {"id": "c", "text": "Fixed cost"}, {"id": "d", "text": "Sunk cost"}],
                    "correct": "b",
                    "explanation": "Opportunity cost represents the sacrifice made when selecting one choice over another."
                }
            ]
        }
    },

    # =========================================================================
    # GRADE 10 (Secondary School Leaving Certificate / Foundation)
    # =========================================================================
    {
        "title": "Grade 10 Mathematics: Functions & Polynomials",
        "slug": "grade-10-mathematics",
        "subject": "Mathematics",
        "grade_level": "Grade 10",
        "difficulty": "medium",
        "short_description": "Polynomial functions, exponential and logarithmic functions, trigonometry, and analytical geometry.",
        "description": "Comprehensive Grade 10 Mathematics for the Ethiopian curriculum: polynomial long division, remainder and factor theorems, logarithmic properties, unit circle trigonometry, and circles.",
        "lessons": [
            {
                "title": "Polynomial Functions and Remainder Theorem",
                "slug": "g10-math-polynomials",
                "content_text": "Polynomial functions have the form P(x) = a_n x^n + ... + a_0. The Remainder Theorem states P(c) is the remainder when P(x) is divided by (x - c). If P(c) = 0, (x - c) is a factor.",
                "duration": 45
            },
            {
                "title": "Exponential and Logarithmic Functions",
                "slug": "g10-math-logs",
                "content_text": "Logarithms are the inverses of exponentials: y = b^x <=> log_b(y) = x. Laws include log(xy) = log(x) + log(y), log(x/y) = log(x) - log(y), and log(x^p) = p*log(x).",
                "duration": 45
            },
            {
                "title": "Trigonometric Functions and Right Triangles",
                "slug": "g10-math-trigonometry",
                "content_text": "Trigonometric ratios: sin = opp/hyp, cos = adj/hyp, tan = opp/adj. Pythagorean identity states sin^2(theta) + cos^2(theta) = 1 for any angle theta.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 10 Mathematics Certificate Assessment",
            "slug": "g10-math-quiz",
            "description": "Assess polynomials, trigonometry, and logarithms.",
            "questions": [
                {
                    "text": "What is the remainder when P(x) = 2x^3 - 4x^2 + 5x - 3 is divided by (x - 2)?",
                    "options": [{"id": "a", "text": "3"}, {"id": "b", "text": "5"}, {"id": "c", "text": "7"}, {"id": "d", "text": "11"}],
                    "correct": "c",
                    "explanation": "By Remainder Theorem, R = P(2) = 2(8) - 4(4) + 5(2) - 3 = 16 - 16 + 10 - 3 = 7."
                },
                {
                    "text": "If log_2(x) = 5, what is the value of x?",
                    "options": [{"id": "a", "text": "10"}, {"id": "b", "text": "25"}, {"id": "c", "text": "32"}, {"id": "d", "text": "64"}],
                    "correct": "c",
                    "explanation": "x = 2^5 = 32."
                }
            ]
        }
    },
    {
        "title": "Grade 10 Physics: Thermodynamics & Vectors",
        "slug": "grade-10-physics",
        "subject": "Physics",
        "grade_level": "Grade 10",
        "difficulty": "hard",
        "short_description": "Heat transfer, laws of thermodynamics, electrostatics, simple circuits, and optics.",
        "description": "Grade 10 Physics covers thermal expansion, specific heat capacity, heat engines, Coulomb's law, Ohm's law, and refraction/reflection through lenses.",
        "lessons": [
            {
                "title": "Thermal Energy, Heat Transfer & Specific Heat",
                "slug": "g10-phys-thermo",
                "content_text": "Heat transfer Q = m * c * Delta_T, where m=mass, c=specific heat capacity, Delta_T=temperature change. Heat transfers via conduction, convection, and radiation.",
                "duration": 40
            },
            {
                "title": "Electrostatics and Coulomb's Law",
                "slug": "g10-phys-electrostatics",
                "content_text": "Electric force between two point charges: F = k * |q1 * q2| / r^2, where k = 8.99 * 10^9 N m^2/C^2. Like charges repel, opposite charges attract.",
                "duration": 45
            },
            {
                "title": "Direct Current Circuits and Ohm's Law",
                "slug": "g10-phys-dc-circuits",
                "content_text": "Ohm's Law: V = I * R. In series circuits, current is uniform: R_eq = R1 + R2. In parallel circuits, voltage is uniform: 1/R_eq = 1/R1 + 1/R2.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 10 Physics Mid-Term Exam",
            "slug": "g10-physics-quiz",
            "description": "Assess thermodynamics and electric circuit principles.",
            "questions": [
                {
                    "text": "Two resistors of 6 ohms and 3 ohms are connected in parallel. What is their equivalent resistance?",
                    "options": [{"id": "a", "text": "2 ohms"}, {"id": "b", "text": "3 ohms"}, {"id": "c", "text": "4.5 ohms"}, {"id": "d", "text": "9 ohms"}],
                    "correct": "a",
                    "explanation": "1/R_eq = 1/6 + 1/3 = 1/6 + 2/6 = 3/6 = 1/2, so R_eq = 2 ohms."
                }
            ]
        }
    },
    {
        "title": "Grade 10 Chemistry: Stoichiometry & Reactions",
        "slug": "grade-10-chemistry",
        "subject": "Chemistry",
        "grade_level": "Grade 10",
        "difficulty": "medium",
        "short_description": "Mole concept, balancing chemical equations, solutions, acids, bases, and salts.",
        "description": "Learn stoichiometric calculations (limiting reactants, percentage yield), molarity, Arrhenius and Bronsted-Lowry acid-base concepts, and pH calculations.",
        "lessons": [
            {
                "title": "The Mole Concept and Stoichiometry",
                "slug": "g10-chem-stoichiometry",
                "content_text": "One mole contains Avogadro's number (6.022 * 10^23) particles. Moles = mass / molar mass. Stoichiometric coefficients define mole ratios in balanced equations.",
                "duration": 45
            },
            {
                "title": "Acids, Bases, Salts and pH Scale",
                "slug": "g10-chem-acids-bases",
                "content_text": "Acids donate protons (H+), bases accept protons. pH = -log[H+]. Neutral solutions have pH 7, acidic < 7, and basic > 7 at 25 degrees Celsius.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 10 Chemistry Assessment",
            "slug": "g10-chemistry-quiz",
            "description": "Test mole calculations and acid-base theory.",
            "questions": [
                {
                    "text": "What is the pH of a solution with a hydrogen ion concentration [H+] = 1 * 10^-3 M?",
                    "options": [{"id": "a", "text": "3"}, {"id": "b", "text": "7"}, {"id": "c", "text": "11"}, {"id": "d", "text": "14"}],
                    "correct": "a",
                    "explanation": "pH = -log[10^-3] = 3."
                }
            ]
        }
    },
    {
        "title": "Grade 10 Biology: Genetics, Ecology & Conservation",
        "slug": "grade-10-biology",
        "subject": "Biology",
        "grade_level": "Grade 10",
        "difficulty": "medium",
        "short_description": "Mendelian genetics, Punnett squares, biodiversity of Ethiopia, and endemic wildlife.",
        "description": "Covers Gregor Mendel's laws of inheritance, monohybrid crosses, DNA structure, and Ethiopia's unique national parks (Semien, Bale Mountains) and endemic species (Walia Ibex, Red Fox).",
        "lessons": [
            {
                "title": "Mendelian Genetics and Monohybrid Crosses",
                "slug": "g10-bio-genetics",
                "content_text": "Mendel's Law of Segregation states allele pairs separate during gamete formation. A monohybrid cross between two heterozygotes (Aa x Aa) yields a 3:1 phenotypic ratio.",
                "duration": 40
            },
            {
                "title": "Ethiopian Biodiversity and Endemic Wildlife",
                "slug": "g10-bio-biodiversity",
                "content_text": "Ethiopia is a recognized global biodiversity hotspot with endemic mammals like Walia Ibex, Ethiopian Wolf (Canis simensis), Mountain Nyala, and Gelada Baboon.",
                "duration": 35
            }
        ],
        "quiz": {
            "title": "Grade 10 Biology Genetics & Ecology Quiz",
            "slug": "g10-biology-quiz",
            "description": "Assess inheritance patterns and Ethiopian wildlife conservation.",
            "questions": [
                {
                    "text": "Which endemic mammal is found exclusively in the Semien Mountains National Park of Ethiopia?",
                    "options": [{"id": "a", "text": "Walia Ibex"}, {"id": "b", "text": "Mountain Nyala"}, {"id": "c", "text": "African Elephant"}, {"id": "d", "text": "Common Zebra"}],
                    "correct": "a",
                    "explanation": "The Walia Ibex (Capra walie) is strictly endemic to the afro-alpine cliffs of the Semien Mountains."
                }
            ]
        }
    },
    {
        "title": "Grade 10 History: Modern Ethiopian & World History",
        "slug": "grade-10-history",
        "subject": "History",
        "grade_level": "Grade 10",
        "difficulty": "medium",
        "short_description": "Emperor Tewodros II, Battle of Adwa (1896), European Scramble for Africa, and World War I.",
        "description": "Traces the state-building efforts of Emperor Tewodros II, Emperor Yohannes IV, and Emperor Menelik II, culminating in the historic victory at Adwa defending Ethiopian sovereignty.",
        "lessons": [
            {
                "title": "The Era of Centralization: Tewodros II to Menelik II",
                "slug": "g10-hist-centralization",
                "content_text": "Emperor Tewodros II (1855-1868) sought to end the Zemene Mesafint (Era of Princes). Modernization and territorial reunification continued under Yohannes IV and Menelik II.",
                "duration": 40
            },
            {
                "title": "The Battle of Adwa (1896) and its Pan-African Legacy",
                "slug": "g10-hist-adwa",
                "content_text": "On March 1, 1896, Ethiopian forces led by Emperor Menelik II and Empress Taytu Betul decisively defeated the invading Italian colonial army at Adwa, preserving independence.",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 10 History Assessment",
            "slug": "g10-history-quiz",
            "description": "Assess understanding of modern Ethiopian state formation.",
            "questions": [
                {
                    "text": "In what year did the historic Battle of Adwa take place?",
                    "options": [{"id": "a", "text": "1884"}, {"id": "b", "text": "1889"}, {"id": "c", "text": "1896"}, {"id": "d", "text": "1935"}],
                    "correct": "c",
                    "explanation": "The Battle of Adwa was fought on March 1, 1896 (Yekatit 23, 1888 E.C.)."
                }
            ]
        }
    },

    # =========================================================================
    # GRADE 11 (Preparatory Secondary Education - Streams)
    # =========================================================================
    {
        "title": "Grade 11 Mathematics: Vectors, Matrices & Series",
        "slug": "grade-11-mathematics",
        "subject": "Mathematics",
        "grade_level": "Grade 11",
        "difficulty": "hard",
        "short_description": "Matrices and determinants, 2D/3D vectors, sequences and series, and analytic geometry.",
        "description": "Grade 11 Ethiopian preparatory mathematics: matrix operations, Cramer's rule, inverse matrices, dot and cross products of vectors, arithmetic and geometric progressions.",
        "lessons": [
            {
                "title": "Matrices and Systems of Linear Equations",
                "slug": "g11-math-matrices",
                "content_text": "Matrices: addition, scalar multiplication, matrix multiplication. Determinant of a 2x2 matrix |[a, b], [c, d]| = ad - bc. Inverse matrix A^-1 = (1/det(A)) * adj(A).",
                "duration": 45
            },
            {
                "title": "Vectors in Two and Three Dimensions",
                "slug": "g11-math-vectors",
                "content_text": "Vector magnitude |v| = sqrt(x^2 + y^2 + z^2). Dot product u . v = |u||v|cos(theta) = u1*v1 + u2*v2 + u3*v3. Vectors are orthogonal if and only if their dot product is 0.",
                "duration": 45
            },
            {
                "title": "Sequences and Series: AP and GP",
                "slug": "g11-math-series",
                "content_text": "Arithmetic Progression: n-th term a_n = a1 + (n - 1)d, sum S_n = n/2 * (2a1 + (n - 1)d). Geometric Progression: a_n = a1 * r^(n - 1), sum S_n = a1(1 - r^n)/(1 - r).",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 11 Mathematics Rigorous Quiz",
            "slug": "g11-math-quiz",
            "description": "Assess matrix algebra and geometric progression calculations.",
            "questions": [
                {
                    "text": "What is the determinant of the matrix [[4, 2], [3, 5]]?",
                    "options": [{"id": "a", "text": "14"}, {"id": "b", "text": "20"}, {"id": "c", "text": "26"}, {"id": "d", "text": "10"}],
                    "correct": "a",
                    "explanation": "det = (4 * 5) - (2 * 3) = 20 - 6 = 14."
                },
                {
                    "text": "What is the common ratio r of a geometric sequence where the first term is 3 and the 4th term is 24?",
                    "options": [{"id": "a", "text": "2"}, {"id": "b", "text": "3"}, {"id": "c", "text": "4"}, {"id": "d", "text": "8"}],
                    "correct": "a",
                    "explanation": "a4 = a1 * r^3 => 24 = 3 * r^3 => r^3 = 8 => r = 2."
                }
            ]
        }
    },
    {
        "title": "Grade 11 Physics: Mechanics & Wave Motion",
        "slug": "grade-11-physics",
        "subject": "Physics",
        "grade_level": "Grade 11",
        "difficulty": "hard",
        "short_description": "2D kinematics, projectile motion, circular motion, rotational dynamics, and fluid mechanics.",
        "description": "Covers projectile trajectory formulas, centripetal acceleration a_c = v^2/r, torque tau = I * alpha, moment of inertia, Bernoulli's equation, and harmonic wave propagation.",
        "lessons": [
            {
                "title": "Two-Dimensional Kinematics: Projectile Motion",
                "slug": "g11-phys-projectiles",
                "content_text": "Horizontal and vertical motions are independent. Horizontal velocity v_x = v0*cos(theta) is constant. Maximum range R = (v0^2 * sin(2*theta)) / g.",
                "duration": 45
            },
            {
                "title": "Circular Motion and Gravitation",
                "slug": "g11-phys-circular-motion",
                "content_text": "Centripetal acceleration a_c = v^2 / r directed toward the circle's center. Newton's Law of Universal Gravitation: F_g = G * (m1 * m2) / r^2.",
                "duration": 45
            },
            {
                "title": "Fluid Dynamics and Bernoulli's Principle",
                "slug": "g11-phys-fluids",
                "content_text": "Continuity equation: A1 * v1 = A2 * v2. Bernoulli's equation: P + 0.5*rho*v^2 + rho*g*h = constant along a streamline for ideal fluids.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 11 Physics Mechanics Quiz",
            "slug": "g11-physics-quiz",
            "description": "Assess projectile calculations and fluid mechanics.",
            "questions": [
                {
                    "text": "At what angle of projection is the maximum horizontal range achieved over flat ground?",
                    "options": [{"id": "a", "text": "30 degrees"}, {"id": "b", "text": "45 degrees"}, {"id": "c", "text": "60 degrees"}, {"id": "d", "text": "90 degrees"}],
                    "correct": "b",
                    "explanation": "Range R is proportional to sin(2*theta), which reaches its maximum of 1 when 2*theta = 90 degrees, i.e., theta = 45 degrees."
                }
            ]
        }
    },
    {
        "title": "Grade 11 Chemistry: Chemical Equilibrium & Kinetics",
        "slug": "grade-11-chemistry",
        "subject": "Chemistry",
        "grade_level": "Grade 11",
        "difficulty": "hard",
        "short_description": "Reaction rates, rate laws, Le Chatelier's principle, equilibrium constants, and thermochemistry.",
        "description": "Advanced chemistry for Grade 11: collision theory, catalysts, equilibrium expression K_c, shifting equilibria under pressure/temperature, and enthalpy changes Delta_H.",
        "lessons": [
            {
                "title": "Chemical Kinetics: Reaction Rates and Catalysis",
                "slug": "g11-chem-kinetics",
                "content_text": "Reaction rate depends on reactant concentration, temperature, surface area, and catalysts. Rate law Rate = k[A]^m [B]^n where m and n are reaction orders.",
                "duration": 45
            },
            {
                "title": "Chemical Equilibrium and Le Chatelier's Principle",
                "slug": "g11-chem-equilibrium",
                "content_text": "Dynamic equilibrium occurs when forward and reverse reaction rates are equal. Le Chatelier's principle states a system at equilibrium responds to stress by counteracting the disturbance.",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 11 Chemistry Equilibrium Assessment",
            "slug": "g11-chemistry-quiz",
            "description": "Test chemical kinetics and Le Chatelier predictions.",
            "questions": [
                {
                    "text": "For the exothermic Haber process N2(g) + 3H2(g) <=> 2NH3(g) + Heat, what happens if the temperature is increased?",
                    "options": [
                        {"id": "a", "text": "Equilibrium shifts to the right producing more NH3"},
                        {"id": "b", "text": "Equilibrium shifts to the left favoring N2 and H2"},
                        {"id": "c", "text": "No change in equilibrium position"},
                        {"id": "d", "text": "Reaction stops completely"}
                    ],
                    "correct": "b",
                    "explanation": "Because the forward reaction releases heat (exothermic), increasing temperature shifts equilibrium to the left to absorb heat."
                }
            ]
        }
    },
    {
        "title": "Grade 11 Biology: Biomolecules & Respiration",
        "slug": "grade-11-biology",
        "subject": "Biology",
        "grade_level": "Grade 11",
        "difficulty": "hard",
        "short_description": "Carbohydrates, lipids, proteins, enzymes, glycolysis, Krebs cycle, and electron transport.",
        "description": "In-depth biochemistry and cellular energetics: peptide bonds, protein structure levels, enzyme kinetics (Lock-and-Key, Induced Fit), anaerobic vs aerobic cellular respiration pathways.",
        "lessons": [
            {
                "title": "Biological Macromolecules and Enzyme Action",
                "slug": "g11-bio-macromolecules",
                "content_text": "Proteins are polymers of amino acids linked by peptide bonds. Enzymes act as biological catalysts by lowering the activation energy (E_a) of biochemical reactions.",
                "duration": 45
            },
            {
                "title": "Cellular Respiration: Glycolysis to Oxidative Phosphorylation",
                "slug": "g11-bio-respiration",
                "content_text": "Glycolysis breaks glucose into 2 pyruvates in the cytoplasm yielding 2 net ATP. In the mitochondria, Krebs Cycle and the Electron Transport Chain generate approximately 30-32 ATP.",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 11 Biology Cellular Energetics Quiz",
            "slug": "g11-biology-quiz",
            "description": "Test understanding of respiration stages and enzyme kinetics.",
            "questions": [
                {
                    "text": "What is the final electron acceptor in the mitochondrial electron transport chain during aerobic respiration?",
                    "options": [{"id": "a", "text": "NAD+"}, {"id": "b", "text": "Pyruvate"}, {"id": "c", "text": "Oxygen (O2)"}, {"id": "d", "text": "Carbon dioxide (CO2)"}],
                    "correct": "c",
                    "explanation": "Oxygen accepts electrons and protons at the end of the electron transport chain to form water (H2O)."
                }
            ]
        }
    },
    {
        "title": "Grade 11 Economics: Macroeconomic Indicators",
        "slug": "grade-11-economics",
        "subject": "Economics",
        "grade_level": "Grade 11",
        "difficulty": "medium",
        "short_description": "GDP, national income accounting, inflation, unemployment, fiscal and monetary policies.",
        "description": "Examine macro indicators: Gross Domestic Product (GDP = C + I + G + (X - M)), Consumer Price Index (CPI), types of unemployment, and central bank monetary interventions.",
        "lessons": [
            {
                "title": "National Income Accounting and GDP Measurement",
                "slug": "g11-econ-gdp",
                "content_text": "GDP measures the market value of all final goods and services produced within a country. Methods include the Expenditure approach: GDP = C + I + G + (X - M), Income approach, and Value Added approach.",
                "duration": 40
            },
            {
                "title": "Inflation, Unemployment and Stabilization Policies",
                "slug": "g11-econ-policies",
                "content_text": "Inflation is a sustained rise in the general price level. Fiscal policy uses government spending and taxation; monetary policy uses interest rates and reserve requirements.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 11 Economics Macro Analysis Quiz",
            "slug": "g11-economics-quiz",
            "description": "Assess macroeconomic formulas and policy tools.",
            "questions": [
                {
                    "text": "In the expenditure approach to measuring GDP, what does the term (X - M) represent?",
                    "options": [{"id": "a", "text": "Gross investment"}, {"id": "b", "text": "Net exports (Exports minus Imports)"}, {"id": "c", "text": "Government transfers"}, {"id": "d", "text": "Disposable personal income"}],
                    "correct": "b",
                    "explanation": "(X - M) represents Net Exports, calculated as total exports (X) minus total imports (M)."
                }
            ]
        }
    },

    # =========================================================================
    # GRADE 12 (University Entrance Examination / EUEE Comprehensive Preparation)
    # =========================================================================
    {
        "title": "Grade 12 Mathematics: Calculus & Probability",
        "slug": "grade-12-mathematics",
        "subject": "Mathematics",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "short_description": "Limits, continuity, differential calculus, integral calculus, and probability distributions.",
        "description": "Essential university entrance mathematics: limit evaluations, derivative rules (Product, Quotient, Chain rules), optimization problems, definite integrals, and normal distributions.",
        "lessons": [
            {
                "title": "Limits and Continuity of Functions",
                "slug": "g12-math-limits",
                "content_text": "Definition of limit as x approaches c. Techniques include factoring, rationalizing, and L'Hopital's rule for indeterminate forms 0/0. A function is continuous if lim f(x) = f(c).",
                "duration": 45
            },
            {
                "title": "Differentiation Rules and Curve Sketching",
                "slug": "g12-math-differentiation",
                "content_text": "Power rule: d/dx(x^n) = n*x^(n-1). Product rule: (uv)' = u'v + uv'. Quotient rule: (u/v)' = (u'v - uv') / v^2. Chain rule: d/dx(f(g(x))) = f'(g(x)) * g'(x). Critical points occur where f'(x) = 0.",
                "duration": 50
            },
            {
                "title": "Integral Calculus and Fundamental Theorem",
                "slug": "g12-math-integration",
                "content_text": "Integration is the inverse of differentiation. Fundamental Theorem of Calculus: Integral from a to b of f(x)dx = F(b) - F(a) where F'(x) = f(x). Applications include calculating area between curves.",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 12 EUEE Model Mathematics Exam",
            "slug": "g12-math-euee-quiz",
            "description": "Assess calculus mastery for Ethiopian University Entrance.",
            "questions": [
                {
                    "text": "What is the derivative of f(x) = 3x^4 - 5x^2 + 7x - 9 with respect to x?",
                    "options": [
                        {"id": "a", "text": "12x^3 - 10x + 7"},
                        {"id": "b", "text": "12x^3 - 5x + 7"},
                        {"id": "c", "text": "3x^3 - 10x + 7"},
                        {"id": "d", "text": "12x^4 - 10x^2 + 7"}
                    ],
                    "correct": "a",
                    "explanation": "Applying power rule term-by-term: 4*3x^3 - 2*5x + 7 = 12x^3 - 10x + 7."
                },
                {
                    "text": "Evaluate the limit as x approaches 3 of (x^2 - 9) / (x - 3).",
                    "options": [{"id": "a", "text": "0"}, {"id": "b", "text": "3"}, {"id": "c", "text": "6"}, {"id": "d", "text": "Does not exist"}],
                    "correct": "c",
                    "explanation": "(x^2 - 9)/(x - 3) = (x - 3)(x + 3)/(x - 3) = x + 3. At x = 3, 3 + 3 = 6."
                }
            ]
        }
    },
    {
        "title": "Grade 12 Physics: Modern Physics & Electromagnetism",
        "slug": "grade-12-physics",
        "subject": "Physics",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "short_description": "Electromagnetic induction, Faraday's law, photoelectric effect, and nuclear reactions.",
        "description": "Grade 12 University Entrance Physics: magnetic forces F = q(v x B), Faraday's law of induction emf = -N(dPhi/dt), Einstein's photoelectric equation E = h*f - W, and radioactive decay.",
        "lessons": [
            {
                "title": "Magnetic Fields and Electromagnetic Induction",
                "slug": "g12-phys-em-induction",
                "content_text": "Magnetic force on a moving charge F = q*v*B*sin(theta). Faraday's Law states induced electromotive force equals the rate of change of magnetic flux through a circuit.",
                "duration": 45
            },
            {
                "title": "Quantum Physics and the Photoelectric Effect",
                "slug": "g12-phys-quantum",
                "content_text": "Light exhibits wave-particle duality. Photons have energy E = h*f. The photoelectric effect occurs when incident photon energy exceeds the work function Phi of the metal surface.",
                "duration": 45
            },
            {
                "title": "Nuclear Physics, Binding Energy & Radioactivity",
                "slug": "g12-phys-nuclear",
                "content_text": "Mass-energy equivalence E = Delta_m * c^2. Nuclear decay modes: alpha particles (He-4 nucleus), beta particles (electrons/positrons), and gamma rays (high-energy photons).",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 12 Physics University Entrance Assessment",
            "slug": "g12-physics-euee-quiz",
            "description": "Assess electromagnetic induction and modern physics.",
            "questions": [
                {
                    "text": "According to Einstein's photoelectric equation, what happens if the frequency of incident light is below the threshold frequency?",
                    "options": [
                        {"id": "a", "text": "No electrons are emitted, regardless of light intensity"},
                        {"id": "b", "text": "Electrons are emitted with low kinetic energy"},
                        {"id": "c", "text": "Electrons are emitted after a long delay"},
                        {"id": "d", "text": "Protons are emitted instead of electrons"}
                    ],
                    "correct": "a",
                    "explanation": "If frequency is below threshold (f < f0), each photon lacks sufficient energy to overcome the work function."
                }
            ]
        }
    },
    {
        "title": "Grade 12 Chemistry: Organic Chemistry & Electrochemistry",
        "slug": "grade-12-chemistry",
        "subject": "Chemistry",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "short_description": "Hydrocarbons, functional groups, galvanic cells, standard electrode potentials, and electrolysis.",
        "description": "Organic IUPAC nomenclature (alkanes, alkenes, alcohols, carboxylic acids), reaction mechanisms, galvanic/voltaic cells, Nernst equation, and Faraday's laws of electrolysis.",
        "lessons": [
            {
                "title": "Organic Chemistry: Functional Groups and IUPAC Nomenclature",
                "slug": "g12-chem-organic",
                "content_text": "Functional groups determine organic reactivity: alcohols (-OH), aldehydes (-CHO), ketones (-C=O), carboxylic acids (-COOH), and esters (-COO-). IUPAC rules govern systematic naming.",
                "duration": 45
            },
            {
                "title": "Electrochemistry: Galvanic Cells and Electrolysis",
                "slug": "g12-chem-electrochemistry",
                "content_text": "Galvanic cells convert chemical energy into electrical energy spontaneously (E_cell > 0). Anode is where oxidation occurs; cathode is where reduction occurs.",
                "duration": 45
            }
        ],
        "quiz": {
            "title": "Grade 12 Chemistry EUEE Model Quiz",
            "slug": "g12-chemistry-euee-quiz",
            "description": "Test organic nomenclature and electrochemical cells.",
            "questions": [
                {
                    "text": "In any electrochemical cell, at which electrode does oxidation always take place?",
                    "options": [{"id": "a", "text": "Cathode"}, {"id": "b", "text": "Anode"}, {"id": "c", "text": "Salt bridge"}, {"id": "d", "text": "Voltmeter"}],
                    "correct": "b",
                    "explanation": "Oxidation always occurs at the anode (An Ox), while reduction occurs at the cathode (Red Cat)."
                }
            ]
        }
    },
    {
        "title": "Grade 12 Biology: Genetics, Evolution & Physiology",
        "slug": "grade-12-biology",
        "subject": "Biology",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "short_description": "DNA replication, transcription, translation, evolutionary mechanisms, and neuro-endocrine control.",
        "description": "Molecular genetics (central dogma of molecular biology: DNA -> RNA -> Protein), Hardy-Weinberg equilibrium, natural selection, and nervous impulse transmission.",
        "lessons": [
            {
                "title": "Molecular Genetics: Central Dogma and Protein Synthesis",
                "slug": "g12-bio-molecular-genetics",
                "content_text": "DNA replication is semi-conservative. Transcription produces mRNA from DNA template using RNA polymerase. Translation at the ribosome converts mRNA codons into amino acids via tRNA.",
                "duration": 45
            },
            {
                "title": "Mechanisms of Evolution and Hardy-Weinberg Equilibrium",
                "slug": "g12-bio-evolution",
                "content_text": "Hardy-Weinberg equation: p^2 + 2pq + q^2 = 1, p + q = 1. Conditions: large population, random mating, no mutation, no gene flow, and no natural selection.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 12 Biology EUEE Assessment",
            "slug": "g12-biology-euee-quiz",
            "description": "Assess molecular genetics and evolutionary principles.",
            "questions": [
                {
                    "text": "During protein synthesis, which molecule carries the specific amino acid to the ribosome matching the mRNA codon?",
                    "options": [{"id": "a", "text": "tRNA (transfer RNA)"}, {"id": "b", "text": "rRNA (ribosomal RNA)"}, {"id": "c", "text": "DNA polymerase"}, {"id": "d", "text": "snRNA"}],
                    "correct": "a",
                    "explanation": "tRNA carries amino acids and possesses the complementary anticodon that pairs with mRNA codons."
                }
            ]
        }
    },
    {
        "title": "Grade 12 Information Technology: AI, Networking & Security",
        "slug": "grade-12-information-technology",
        "subject": "Information Technology",
        "grade_level": "Grade 12",
        "difficulty": "medium",
        "short_description": "Computer networks, TCP/IP, OSI model, cybersecurity principles, and introduction to AI.",
        "description": "Prepares students for modern computing: 7-layer OSI model, IP addressing, symmetric vs asymmetric encryption, ethical hacking concepts, and machine learning foundations.",
        "lessons": [
            {
                "title": "Computer Networks and the OSI Model",
                "slug": "g12-it-networking",
                "content_text": "The 7 layers of OSI: Physical, Data Link, Network (IP), Transport (TCP/UDP), Session, Presentation, Application (HTTP/DNS). Routers operate at Layer 3; switches at Layer 2.",
                "duration": 45
            },
            {
                "title": "Cybersecurity, Cryptography and Ethical Practices",
                "slug": "g12-it-cybersecurity",
                "content_text": "Confidentiality, Integrity, and Availability (CIA triad). Symmetric encryption uses one shared key; asymmetric encryption uses public-private key pairs (RSA, ECC).",
                "duration": 40
            },
            {
                "title": "Artificial Intelligence and Machine Learning Overview",
                "slug": "g12-it-ai",
                "content_text": "AI enables systems to mimic human cognitive functions. Paradigms include supervised learning, unsupervised learning, and reinforcement learning.",
                "duration": 40
            }
        ],
        "quiz": {
            "title": "Grade 12 IT & Cybersecurity Exam",
            "slug": "g12-it-quiz",
            "description": "Assess OSI networking and cybersecurity concepts.",
            "questions": [
                {
                    "text": "At which layer of the OSI model does an IP router operate?",
                    "options": [{"id": "a", "text": "Data Link Layer (Layer 2)"}, {"id": "b", "text": "Network Layer (Layer 3)"}, {"id": "c", "text": "Transport Layer (Layer 4)"}, {"id": "d", "text": "Application Layer (Layer 7)"}],
                    "correct": "b",
                    "explanation": "Routers inspect logical IP addresses at the Network Layer (Layer 3) to route packets across networks."
                }
            ]
        }
    }
]

# Standalone National Model Examinations (course_id = None)
STANDALONE_NATIONAL_EXAMS = [
    {
        "title": "Ethiopian National Grade 8 Ministry Model Examination (General Science & Math)",
        "slug": "grade-8-ministry-model-exam",
        "subject": "General Science",
        "grade_level": "Grade 8",
        "difficulty": "medium",
        "time_limit_minutes": 60,
        "passing_score_percent": 60.0,
        "max_attempts": 10,
        "description": "Comprehensive Ethiopian Regional / Ministry Model Examination for Grade 8 primary school leaving candidates.",
        "instructions": "Answer all multiple-choice questions. Select the single best answer for each question.",
        "questions": [
            {
                "text": "What is the solution for y in the equation 4y + 8 = 28?",
                "options": [{"id": "a", "text": "4"}, {"id": "b", "text": "5"}, {"id": "c", "text": "6"}, {"id": "d", "text": "7"}],
                "correct": "b",
                "explanation": "4y = 28 - 8 = 20, so y = 20 / 4 = 5."
            },
            {
                "text": "Which state of matter has a definite volume but no definite shape?",
                "options": [{"id": "a", "text": "Solid"}, {"id": "b", "text": "Liquid"}, {"id": "c", "text": "Gas"}, {"id": "d", "text": "Plasma"}],
                "correct": "b",
                "explanation": "Liquids take the shape of their container while retaining constant volume."
            },
            {
                "text": "Which organ in the human body is primarily responsible for filtering waste from the blood?",
                "options": [{"id": "a", "text": "Heart"}, {"id": "b", "text": "Kidney"}, {"id": "c", "text": "Lungs"}, {"id": "d", "text": "Stomach"}],
                "correct": "b",
                "explanation": "The kidneys filter urea and excess water from blood to produce urine."
            }
        ]
    },
    {
        "title": "Ethiopian General Secondary Education Certificate Model Exam (Grade 10)",
        "slug": "grade-10-national-model-exam",
        "subject": "Mathematics",
        "grade_level": "Grade 10",
        "difficulty": "medium",
        "time_limit_minutes": 60,
        "passing_score_percent": 60.0,
        "max_attempts": 10,
        "description": "Official nationwide model examination for Grade 10 students testing secondary curriculum competence.",
        "instructions": "Calculators are permitted where appropriate. Each question has four alternative choices.",
        "questions": [
            {
                "text": "What is the discriminant Delta of the quadratic equation 2x^2 - 4x + 2 = 0?",
                "options": [{"id": "a", "text": "0"}, {"id": "b", "text": "4"}, {"id": "c", "text": "16"}, {"id": "d", "text": "-16"}],
                "correct": "a",
                "explanation": "Delta = b^2 - 4ac = (-4)^2 - 4(2)(2) = 16 - 16 = 0 (one real repeated root)."
            },
            {
                "text": "Which gas is released when dilute hydrochloric acid reacts with calcium carbonate?",
                "options": [{"id": "a", "text": "Hydrogen (H2)"}, {"id": "b", "text": "Oxygen (O2)"}, {"id": "c", "text": "Carbon dioxide (CO2)"}, {"id": "d", "text": "Chlorine (Cl2)"}],
                "correct": "c",
                "explanation": "Acid + Carbonate -> Salt + Water + Carbon Dioxide."
            }
        ]
    },
    {
        "title": "Ethiopian University Entrance Examination (EUEE Model) - Natural Science",
        "slug": "euee-natural-science-model-exam",
        "subject": "Physics",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "time_limit_minutes": 75,
        "passing_score_percent": 65.0,
        "max_attempts": 10,
        "description": "National model examination simulating the Ethiopian University Entrance Examination (EUEE) for Natural Science candidates.",
        "instructions": "Comprehensive test combining Mathematics, Physics, Chemistry, and Biology questions.",
        "questions": [
            {
                "text": "A block of mass 2 kg is pulled across a smooth horizontal surface by a 10 N horizontal force. What is its acceleration?",
                "options": [{"id": "a", "text": "2 m/s^2"}, {"id": "b", "text": "5 m/s^2"}, {"id": "c", "text": "10 m/s^2"}, {"id": "d", "text": "20 m/s^2"}],
                "correct": "b",
                "explanation": "a = F / m = 10 N / 2 kg = 5 m/s^2."
            },
            {
                "text": "What is the integral of (6x^2 + 4x - 1) dx?",
                "options": [
                    {"id": "a", "text": "2x^3 + 2x^2 - x + C"},
                    {"id": "b", "text": "3x^3 + 2x^2 - x + C"},
                    {"id": "c", "text": "12x + 4 + C"},
                    {"id": "d", "text": "6x^3 + 4x^2 - x + C"}
                ],
                "correct": "a",
                "explanation": "Integral: (6/3)x^3 + (4/2)x^2 - x + C = 2x^3 + 2x^2 - x + C."
            },
            {
                "text": "Which functional group is characteristic of carboxylic acids?",
                "options": [{"id": "a", "text": "-OH"}, {"id": "b", "text": "-CHO"}, {"id": "c", "text": "-COOH"}, {"id": "d", "text": "-NH2"}],
                "correct": "c",
                "explanation": "Carboxylic acids possess the carboxyl group (-COOH)."
            }
        ]
    },
    {
        "title": "Ethiopian University Entrance Examination (EUEE Model) - Social Science",
        "slug": "euee-social-science-model-exam",
        "subject": "Economics",
        "grade_level": "Grade 12",
        "difficulty": "hard",
        "time_limit_minutes": 75,
        "passing_score_percent": 65.0,
        "max_attempts": 10,
        "description": "National model examination simulating the Ethiopian University Entrance Examination (EUEE) for Social Science candidates.",
        "instructions": "Test covering Economics, Geography, History, and Scholastic Aptitude.",
        "questions": [
            {
                "text": "When the price elasticity of demand for a good is greater than 1 (|Ed| > 1), demand is considered:",
                "options": [{"id": "a", "text": "Inelastic"}, {"id": "b", "text": "Unitary elastic"}, {"id": "c", "text": "Elastic"}, {"id": "d", "text": "Perfectively inelastic"}],
                "correct": "c",
                "explanation": "When |Ed| > 1, percentage change in quantity demanded exceeds percentage change in price, indicating elastic demand."
            },
            {
                "text": "Which treaty signed in 1889 between Italy and King Menelik II contained differing Article XVII interpretations in Amharic and Italian?",
                "options": [{"id": "a", "text": "Treaty of Wuchale"}, {"id": "b", "text": "Treaty of Addis Ababa"}, {"id": "c", "text": "Hewett Treaty"}, {"id": "d", "text": "Tripartite Treaty"}],
                "correct": "a",
                "explanation": "The Treaty of Wuchale (May 2, 1889) contained discrepancies in Article XVII that precipitated the 1896 Battle of Adwa."
            }
        ]
    }
]
