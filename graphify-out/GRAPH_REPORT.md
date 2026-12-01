# Graph Report - skhuang  (2026-12-01)

## Corpus Check
- 277 files · ~46,090 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1095 nodes · 1631 edges · 75 communities
- Extraction: 81% EXTRACTED · 19% INFERRED · 0% AMBIGUOUS · INFERRED: 303 edges (avg confidence: 0.84)
- Token cost: 1,747,073 input · 0 output

## Community Hubs (Navigation)
- Rendering & Visual Match
- Materials & Stylized Craft
- Lighting & Horror Styles
- Fantasy, RPG & Folk
- Animation & Simulation
- Low-Poly, Voxel & Console Eras
- Hard Surface, Shooter & Stealth
- VFX, Action & Surreal
- Sculpting, UV & Textures
- Camera, Archviz & Brutalism
- Vehicles & Retro-Futurism
- Hair & Painterly Styles
- Asset Optimization & Modeling
- Vegetation & Booth Viewer
- Geometry Nodes Systems
- Soulslike & Survival
- Strategy Sim & Isometric
- Gaeavilla Green Certification
- Routing Hub & Pixel Styles
- Realism & Photogrammetry
- Export Pipeline
- QA & MCP Screenshots
- Unity & Unreal Export
- Anime Cel Style
- Environment Art & Mood
- Yangyue Health Vacation Flyer
- Herb Wellness Research Claims
- Rigging & Mechanical Rigs
- Found Footage Horror
- Body Horror & Dystopia
- Compositing & Grading
- Creature Anatomy
- LOD Pipeline & Greebles
- Lookdev Workflow
- Procedural Modeling
- Scene Assembly
- Retopology
- Flying & Quadruped Creatures
- Mutation Cues
- Character Face Topology
- Polycount & Texel Budgets
- Comic Book Ink Style
- Godot Export
- Qiuyue Retreat Brochure
- Wellness Testimonials
- Character Archetypes
- Metroidvania & Roguelike
- Racing & Sports
- Destruction Physics
- Blender MCP Protocol
- Blender Director Workflow
- Environment Composition
- Modular Kit Design
- Cartoon & Chibi Proportions
- Collision Proxies
- Noir Lighting
- Prop Artist & Kitbash
- Universal Asset Pipeline
- Facial Retopology
- Humanoid Rig & Weights
- Biome Cheatsheet
- Blender MCP Server Config
- Wellness Poster & Yoga
- Open World Landmarks
- Manga Value Design
- Set Dressing
- Grade Presets
- Cozy Mood
- Fantasy Ancestries
- Apocalypse & Biome Routers
- Skill Routing Reference
- Engine Collision Naming
- Historical Worlds
- Beauty Pass Stack
- Render Pass Presets

## God Nodes (most connected - your core abstractions)
1. `Skill Routing Table` - 95 edges
2. `Environment Artist` - 43 edges
3. `Materials Skill` - 34 edges
4. `Lighting Artist Skill` - 28 edges
5. `Horror Style Specialist Skill` - 27 edges
6. `Compositing` - 24 edges
7. `Camera Cinematography Skill` - 23 edges
8. `Character Artist Skill` - 23 edges
9. `Rendering Skill` - 22 edges
10. `Creature Artist` - 20 edges

## Surprising Connections (you probably didn't know these)
- `board()` --semantically_similar_to--> `Leaf Atlas Rules`  [INFERRED] [semantically similar]
  index.html → .claude/skills/vegetation-artist/SKILL.md
- `Horror Polycount Approach` --conceptually_related_to--> `LOD Pipeline Skill`  [AMBIGUOUS]
  .claude/skills/horror-style/SKILL.md → .claude/skills/lod-pipeline/SKILL.md
- `Hand-Painted Texture Workflow` --conceptually_related_to--> `ORM Packing (R=AO, G=Roughness, B=Metallic)`  [AMBIGUOUS]
  .claude/skills/stylized-style/SKILL.md → .claude/skills/texture-workflow/references/orm-packing.md
- `Simplified Collision Meshes` --conceptually_related_to--> `Silhouette Protection`  [AMBIGUOUS]
  .claude/skills/physics-sim/SKILL.md → .claude/skills/lod-pipeline/references/lod-budgets.md
- `Greebles (instanced, COL_Greebles)` --semantically_similar_to--> `Scatter System Pattern`  [INFERRED] [semantically similar]
  .claude/skills/hard-surface/SKILL.md → .claude/skills/geometry-nodes/SKILL.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Cloth sim pipeline: pins, settle, sim, bake** — _claude_skills_cloth_sim_skill_cloth_vertex_groups, _claude_skills_cloth_sim_skill_pre_roll_settle, _claude_skills_cloth_sim_references_cloth_settings_presets_cloth_settings_presets, _claude_skills_cloth_sim_references_pin_and_collide_pins_and_collision, _claude_skills_cloth_sim_skill_cloth_bake_targets [EXTRACTED 1.00]
- **Exhibit booth scene construction flow** — index_build, index_cabinet, index_prism, index_board, index_woodtexture [EXTRACTED 1.00]
- **Fantasy Subgenres** — _claude_skills_fantasy_worlds_references_dark_fantasy_dark_fantasy, _claude_skills_fantasy_worlds_references_high_fantasy_high_fantasy, _claude_skills_fantasy_worlds_references_medieval_medieval, _claude_skills_fantasy_worlds_references_urban_fantasy_urban_fantasy [EXTRACTED 1.00]
- **Procedural Weathering Node Groups on Master Materials** — _claude_skills_materials_references_procedural_patterns_edge_wear, _claude_skills_materials_references_procedural_patterns_dirt_accumulation, _claude_skills_materials_references_procedural_patterns_rust_overlay, _claude_skills_materials_references_procedural_patterns_moss_growth, _claude_skills_materials_references_procedural_patterns_water_staining, _claude_skills_materials_references_procedural_patterns_master_graph_pattern, _claude_skills_materials_skill_master_material_library [EXTRACTED 1.00]
- **Sci-Fi / Punk World Lanes** — _claude_skills_sci_fi_punk_worlds_references_cyberpunk_cyberpunk, _claude_skills_sci_fi_punk_worlds_references_diesel_atom_dieselpunk_atompunk, _claude_skills_sci_fi_punk_worlds_references_hard_space_hard_scifi_space, _claude_skills_sci_fi_punk_worlds_references_solar_bio_clock_solarpunk_biopunk_clockpunk, _claude_skills_sci_fi_punk_worlds_references_steampunk_steampunk [EXTRACTED 1.00]
- **Reference Image Match Phase Pipeline** — _claude_skills_references_reference_image_match_reference_analysis, _claude_skills_references_reference_image_match_camera_match, _claude_skills_references_reference_image_match_geometry_tiers, _claude_skills_references_reference_image_match_materials_match, _claude_skills_references_reference_image_match_lighting_match, _claude_skills_references_reference_image_match_rendering_grading_match, _claude_skills_references_reference_image_match_screenshot_comparison_loop [EXTRACTED 1.00]
- **RPG Family Subtypes** — _claude_skills_genre_rpg_references_rpg_subtypes_jrpg, _claude_skills_genre_rpg_references_rpg_subtypes_crpg, _claude_skills_genre_rpg_references_rpg_subtypes_arpg, _claude_skills_genre_rpg_references_rpg_subtypes_mmorpg [EXTRACTED 1.00]
- **Gaeavilla nature wellness experiences** — tex_p5_mind_body_yoga_healing, tex_p5_negative_ion_garden, tex_p5_barefoot_garden_walk, tex_p5_herbal_hydrotherapy_pool [EXTRACTED 1.00]
- **Research cited as evidence for vacation benefits** — tex_p6_brooks_gump_syracuse_study, tex_p6_bmc_public_health_study, tex_p6_health_net_benefits_of_vacations [EXTRACTED 1.00]
- **Claimed health and performance benefits of nature vacations** — tex_p6_stress_reduction_44, tex_p6_cardiovascular_risk_30, tex_p6_deep_sleep_repair, tex_p6_decision_performance_8 [EXTRACTED 1.00]
- **Genre Readability Language (sightlines, shadows, tiles, resource reads)** — claude_skills_genre_shooter_skill_sightlines, claude_skills_genre_stealth_skill_shadows_are_gameplay, claude_skills_genre_strategy_sim_skill_tile_clarity, claude_skills_genre_survival_skill_resources_read_at_speed, claude_skills_genre_soulslike_skill_lethal_clear_enemy_silhouettes [INFERRED 0.75]
- **Tension Through Sparsity and Emptiness** — _claude_skills_horror_style_skill_sparse_detail_rule, _claude_skills_horror_style_references_analog_props_one_narrative_prop_per_room, _claude_skills_liminal_space_style_skill_liminal_tenets, _claude_skills_horror_style_skill_horror_core_tenets [INFERRED 0.75]
- **Polygon Reduction by Distance/LOD** — _claude_skills_hard_surface_references_greeble_patterns_greeble_scatter_rules, _claude_skills_lod_pipeline_skill_lod_budgets, _claude_skills_isometric_style_skill_iso_asset_rules, _claude_skills_lod_pipeline_skill_lod_generation_methods [INFERRED 0.75]
- **Scan/high-poly to game mesh pipeline** — _claude_skills_realistic_style_skill_high_poly_workflow, _claude_skills_realistic_style_references_scan_cleanup_scan_retopology_path, _claude_skills_realistic_style_references_scan_cleanup_albedo_extraction, _claude_skills_references_naming_conventions_lod_naming [INFERRED 0.75]
- **Silhouette-first proportion language across character styles** — _claude_skills_cartoon_style_skill_silhouette_first, _claude_skills_character_archetypes_references_role_kits_signature_props_silhouette, _claude_skills_chibi_style_references_chibi_proportions_chibi_proportions, _claude_skills_character_artist_skill_proportion_standards, _claude_skills_character_archetypes_skill_character_archetypes [INFERRED 0.75]
- **Silhouette-First Reduction Principle** — _claude_skills_lod_pipeline_references_lod_budgets_silhouette_protection, _claude_skills_lowpoly_style_skill_silhouette_test, _claude_skills_minimalist_style_references_reduction_rules_remove_bevels_greebles_first, _claude_skills_noir_style_skill_silhouette_readability [INFERRED 0.75]
- **Simplified proxy geometry for physics** — _claude_skills_cloth_sim_references_pin_and_collide_simplified_body_collider, _claude_skills_collision_proxy_skill_collider_types, _claude_skills_collision_proxy_references_collider_recipes_collider_recipes, _claude_skills_collision_proxy_skill_collider_authoring_rules [INFERRED 0.75]
- **Animation timing and cycle system** — claude_skills_animation_skill_animation_principles, claude_skills_animation_references_combat_animation_attack_phases, claude_skills_animation_references_walk_cycle_walk_key_poses, claude_skills_animation_skill_locomotion_cycles, claude_skills_animation_skill_graph_editor_workflow [INFERRED 0.85]
- **Tri/texture budget tiers across styles** — _claude_skills_references_polycount_budgets_polycount_budgets, _claude_skills_prop_artist_references_prop_tiers_prop_tiers_budgets, _claude_skills_psx_horror_style_references_psx_horror_budgets_psx_horror_budgets, _claude_skills_references_polycount_budgets_style_modifiers, _claude_skills_references_polycount_budgets_texture_budgets [INFERRED 0.85]
- **Asset Validation Gates** — _claude_skills_references_validation_checklist_doc, _claude_skills_references_visual_match_checklist_doc, _claude_skills_retopology_skill_retopo_validation, _claude_skills_rendering_skill_reference_image_validation [INFERRED 0.85]
- **Sculpt-to-Engine Texture Pipeline** — _claude_skills_sculpting_skill_sculpting, _claude_skills_texture_workflow_skill_bake_setup, _claude_skills_uv_workflow_skill_uv_workflow, _claude_skills_texture_workflow_skill_texture_workflow, _claude_skills_texture_workflow_references_orm_packing_orm_packing [INFERRED 0.85]
- **Cel shading stack** — claude_skills_anime_style_skill_flat_tonal_regions, claude_skills_anime_style_skill_hard_shadow_terminators, claude_skills_anime_style_skill_shader_toon_colorramp, claude_skills_anime_style_references_cel_shader_setup_colorramp_constant_stops, claude_skills_anime_style_skill_inverted_hull_outline, claude_skills_anime_style_skill_single_key_light [INFERRED 0.85]
- **Engine Collision Naming & Export Pipeline** — claude_skills_collision_proxy_references_engine_naming_engine_collision_naming, claude_skills_collision_proxy_references_engine_naming_ucx_naming, claude_skills_collision_proxy_references_engine_naming_col_prefix, claude_skills_export_pipeline_skill_collision_export, claude_skills_export_pipeline_references_engine_import_unreal_engine_5_import [INFERRED 0.85]
- **Engine Export Pre-Flight & Verification** — _claude_skills_unity_export_skill_unity_preflight, _claude_skills_unreal_export_skill_unreal_preflight, _claude_skills_unity_export_references_unity_checklist_unity_import_checklist, _claude_skills_unreal_export_references_unreal_checklist_unreal_import_checklist [INFERRED 0.85]
- **Game LOD chains ending in impostors** — _claude_skills_vegetation_artist_references_tree_lod_tree_lod, _claude_skills_vehicle_artist_references_vehicle_lod_targets_vehicle_lod_targets, _claude_skills_vehicle_artist_skill_lod_guidance, _claude_skills_vegetation_artist_skill_impostor [INFERRED 0.85]
- **Genre Gameplay Readability Rules** — _claude_skills_genre_action_combat_references_combat_readability_combat_readability, _claude_skills_genre_puzzle_platformer_references_platform_readability_platform_readability, _claude_skills_genre_racing_sports_references_speed_readability_speed_readability, _claude_skills_genre_metroidvania_roguelike_references_module_kits_module_kits [INFERRED 0.85]
- **Geometry Nodes Scatter Family** — claude_skills_geometry_nodes_skill_scatter_system, claude_skills_geometry_nodes_references_scatter_systems_rock_scatter, claude_skills_geometry_nodes_references_scatter_systems_grass_scatter, claude_skills_geometry_nodes_references_scatter_systems_debris_scatter, claude_skills_geometry_nodes_references_scatter_systems_instance_count_cap [INFERRED 0.85]
- **Non-destructive Hard Surface Modifier Stack** — claude_skills_hard_surface_skill_boolean_workflow, claude_skills_hard_surface_skill_bevel_workflow, claude_skills_hard_surface_skill_hard_edge_management, claude_skills_hard_surface_references_boolean_workflow_stack_order [INFERRED 0.85]
- **Horror Style Skill Ecosystem** — _claude_skills_horror_style_skill_horror_style, _claude_skills_indie_horror_aesthetics_skill_indie_horror_aesthetics, _claude_skills_liminal_space_style_skill_liminal_space_style, _claude_skills_lighting_skill_horror_lighting, _claude_skills_lighting_references_horror_lighting_setups_horror_lighting_setups [INFERRED 0.85]
- **LOD optimization pipeline** — claude_skills_asset_optimization_skill_lod_generation, claude_skills_asset_optimization_skill_decimate_modifier, claude_skills_asset_optimization_references_lod_strategies_decimate_settings, claude_skills_asset_optimization_references_lod_strategies_silhouette_preservation, claude_skills_asset_optimization_references_lod_strategies_impostor_lod3 [INFERRED 0.85]
- **PS1/Low-Poly Retro Rendering Toolkit** — _claude_skills_lowpoly_style_references_ps1_aesthetic_affine_texture_warp, _claude_skills_lowpoly_style_references_ps1_aesthetic_vertex_jitter, _claude_skills_lowpoly_style_references_ps1_aesthetic_nearest_neighbor_filtering, _claude_skills_lowpoly_style_references_ps1_aesthetic_distance_fog, _claude_skills_lowpoly_style_skill_no_subdivision_rule, _claude_skills_lowpoly_style_skill_vertex_colors_and_atlas [INFERRED 0.85]
- **MCP screenshot-based validation loop** — _claude_skills_qa_review_skill_qa_review, _claude_skills_references_mcp_tools_get_viewport_screenshot, _claude_skills_references_mcp_integration_reference_image_mcp_loop, _claude_skills_qa_review_references_screenshot_angles_required_screenshot_angles, _claude_skills_references_mcp_integration_mcp_execution_protocol [INFERRED 0.85]
- **Modular Kit Production Flow** — claude_skills_environment_artist_skill_modular_kit_workflow, claude_skills_environment_artist_references_modular_kits_modular_kit_design, claude_skills_environment_artist_references_modular_kits_minimum_viable_kit, claude_skills_environment_artist_references_modular_kits_trim_sheet_layout, claude_skills_environment_artist_references_modular_kits_kit_validation, claude_skills_export_pipeline_skill_batch_export_modular_kits [INFERRED 0.85]
- **Modular Kit Texture Reuse** — _claude_skills_texture_workflow_skill_texture_atlas_strategy, _claude_skills_uv_workflow_skill_modular_uv_atlas, _claude_skills_uv_workflow_references_trim_sheets_trim_sheets, _claude_skills_uv_workflow_skill_texel_density [INFERRED 0.85]
- **Mood / Style Art Direction Skills** — claude_skills_cozy_wholesome_mood_skill_cozy_wholesome_mood, claude_skills_dark_gritty_mood_skill_dark_gritty_mood, claude_skills_dream_surreal_mood_skill_dream_surreal_mood, claude_skills_dream_weirdcore_style_skill_dream_weirdcore_style, claude_skills_cosmic_eldritch_horror_skill_cosmic_eldritch_horror, claude_skills_comic_book_style_skill_comic_book_style [INFERRED 0.85]
- **Visual console era look references** — _claude_skills_visual_console_eras_references_crt_vhs_film_crt_vhs_film, _claude_skills_visual_console_eras_references_ps1_ps2_ps1_ps2, _claude_skills_visual_console_eras_references_ps3_ps5_ps3_ps5, _claude_skills_visual_console_eras_skill_era_constraints [INFERRED 0.85]
- **Hospital-backed wellness living pitch** — tex_p1_tzu_chi_hospital, tex_p1_yangyue_meidi, tex_p1_health_wellness_care, tex_p1_outdoor_yoga_scene [INFERRED 0.85]
- **Qiuyue restorative healing model** — tex_p2_healing_environment, tex_p2_care_services, tex_p2_post_treatment_recuperation, tex_p2_continued_healing_power [INFERRED 0.85]
- **Gaeavilla resident recovery testimonials via integrated care and exercise** — tex_p3_chairman_liu_lung_cancer_case, tex_p3_parkinsons_patient_testimony, tex_p3_chairman_liu_daily_exercise, tex_p3_integrated_chinese_western_medicine [INFERRED 0.85]
- **Hospital-Resort Health Tourism Partnership** — tex_p4_hualien_tzu_chi_hospital, tex_p4_preventive_medicine_center, tex_p4_yangyue_resort, tex_p4_package_3d2n [INFERRED 0.85]
- **Sustainability certifications and low-carbon stay** — tex_p5_green_travel_seal, tex_p5_good_travel_seal, tex_p5_gstc_certification, tex_p5_carbon_footprint_label, tex_p5_carbon_reduction_per_night [INFERRED 0.85]

## Communities (75 total, 0 thin omitted)

### Community 0 - "Rendering & Visual Match"
Cohesion: 0.06
Nodes (46): AgX Color Management, Camera Match (Phase 1), Reference Image Match Workflow, Gap Categories Priority List, Three-Tier Geometry Match (Silhouette/Panel Breaks/Greebles), Lighting Match (Phase 4), Materials Match (Phase 3), Reference Analysis (Phase 0) (+38 more)

### Community 1 - "Materials & Stylized Craft"
Cohesion: 0.06
Nodes (41): Mascot Cue Set (Oversized Head, Stitched Seams, Jaw Hinges), Mascot Cues, Bright Palette with One Sick Shift, Craft Materials (Felt, Plush, Plastic), Friendly Shapes + Dead Eyes, Mascot / Puppet Horror Skill, Dirt Accumulation, Edge Wear (+33 more)

### Community 2 - "Lighting & Horror Styles"
Cohesion: 0.06
Nodes (44): Analog Props (Horror), One Narrative Prop Per Room, Blind Corners, Horror Layouts, Room Flow (Entry lit -> Transition dim -> Reveal dark -> Payoff), Vertical Compression, Horror Core Tenets (less is more, familiar made wrong, light as enemy), Horror Lighting Guidelines (8:1 contrast, single source, flicker 1-2 lights) (+36 more)

### Community 3 - "Fantasy, RPG & Folk"
Cohesion: 0.05
Nodes (31): Broken Grandeur, Corrupted Nature, Dark Fantasy, Rusted Armor, Clean Heraldry, Glowing Crystals, High Fantasy, Magical Infrastructure (+23 more)

### Community 4 - "Animation & Simulation"
Cohesion: 0.06
Nodes (33): Cloth Bake Targets Reference, Cloth Settings Presets, Pins & Collision, Simplified Body Collider (capsules/low mesh), Cloth Bake Targets, Cloth Sim Skill, Cloth Vertex Groups (PIN_Cloth, COL_Ignore, STIFF_High), Pre-Roll Settle (+25 more)

### Community 5 - "Low-Poly, Voxel & Console Eras"
Cohesion: 0.06
Nodes (32): Tree LOD3 Impostor, LOD Budget Table, _LOD0..N Naming Convention, LOD Validation Checklist, Silhouette Check at Transition Distance, Affine Texture Warp, Mandatory Distance Fog, Modern PS1-Style (Lethal Company) (+24 more)

### Community 6 - "Hard Surface, Shooter & Stealth"
Cohesion: 0.07
Nodes (37): BR / Extraction reference, Circle / Extract Beacon Clarity, High vs Low Loot Visual Language, Landmarks for Rotation, FPS vs TPS reference, FPS First-Person Scale (weapon FOV clear), TPS Over-Shoulder Framing, Genre: Shooter skill (+29 more)

### Community 7 - "VFX, Action & Surreal"
Cohesion: 0.06
Nodes (30): Budgeted Destructibles, Combat Readability, Contrasting Enemy Silhouettes, No Camouflage Clutter on Playable Path, Genre: Action / Combat Skill, Contrasted Landing Pads, Deadly vs Safe Materials Distinct, Platform Readability (+22 more)

### Community 8 - "Sculpting, UV & Textures"
Cohesion: 0.08
Nodes (33): Alpha Stamps, Brush Guide, Multires Level Guide, Sculpt Brush Settings, Dam Standard Brush, Damage & Wear Techniques, Dyntopo (Dynamic Topology), Hard Surface Sculpting (+25 more)

### Community 9 - "Camera, Archviz & Brutalism"
Cohesion: 0.08
Nodes (27): Board-Formed Concrete, Brutalist Forms, Overcast Skylight, Slit Windows, Brutalist Mood Skill, Camera Move Library, Handheld Camera Move (unease), DoF Guide (+19 more)

### Community 10 - "Vehicles & Retro-Futurism"
Cohesion: 0.07
Nodes (27): Aero Cues, Aurora Ribbons, Glossy White Devices, Water Drops and Glass Orbs, Frutiger Aero Style Skill, Synthwave, Vaporwave, VHS / Soft Glitch (+19 more)

### Community 11 - "Hair & Painterly Styles"
Cohesion: 0.08
Nodes (30): Oil Painting, Visible Stroke Normals (Impasto), Backruns (Darker Edges), Watercolor, Painterly Style Skill, Pigment/Paper Overlay, Soft Terminators, Cinematic vs Game Hair reference (+22 more)

### Community 12 - "Asset Optimization & Modeling"
Cohesion: 0.08
Nodes (30): Silhouette Readability Freeze-frame Test, Decimate Settings per Asset Type, Impostor LOD3 (Billboard/Octahedral), LOD Strategies, Silhouette Preservation Check, Asset Optimization Skill, Audit Checklist (Geometry/UVs/Materials/Organization), Decimate Modifier (Planar/Collapse) (+22 more)

### Community 13 - "Vegetation & Booth Viewer"
Cohesion: 0.09
Nodes (18): Leaf Atlas Reference, Tree LOD Chain (LOD0-LOD3), VC_Wind Vertex Color (0 trunk to 1 tips), Game Plant Structure (trunk, branches, leaves, impostor), Billboard Impostor, Vegetation Artist Skill, board(), build() (+10 more)

### Community 14 - "Geometry Nodes Systems"
Cohesion: 0.10
Nodes (26): Building Generators reference, Separate Module Output (SM_Env_Building_*), Building Node Stack Pattern, Building Parametric Inputs (floor_count, seed, ...), Roof Variants (flat/pitched/parapet), Window Cut Pattern, Scatter Systems reference, Debris Scatter (Poisson disk) (+18 more)

### Community 15 - "Soulslike & Survival"
Cohesion: 0.13
Nodes (20): POI Color Coding, Souls Spaces reference, Armor/Enemy Contrast on Stone Greys, Mist Thresholds, Sparse Safe Lights (bonfire landmarks), Vertical Loops & Elevator Reveals, Genre: Soulslike skill, Fog Gates (+12 more)

### Community 16 - "Strategy Sim & Isometric"
Cohesion: 0.16
Nodes (18): Iso Camera Reference, Tile Footprints (1x1, 2x2, 1x2), Iso Asset Rules (readable from iso, tile footprint, height clarity), Iso Camera Setup (orthographic, locked angle), Isometric Style Skill, Sim Props reference, Clear Plot Borders, Soft Non-Blocking Happiness/Decor Props (+10 more)

### Community 17 - "Gaeavilla Green Certification"
Cohesion: 0.17
Nodes (14): Barefoot Garden Stroll (赤腳漫步花園), Gaeavilla Wellness & Certification Brochure Page (p5), Carbon Footprint Label (環境部碳足跡標籤), Certification (認證), Gaeavilla Resort (秧悅美地度假酒店), Good Travel Seal 2024-2026 (Silver), Green Travel Seal (2023, 2024), GSTC Sustainable Hotel Certification (CU-GSTC) (+6 more)

### Community 18 - "Routing Hub & Pixel Styles"
Cohesion: 0.22
Nodes (11): HD-2D Stack (env 3D -> pixel chars -> fog -> DoF -> bloom -> warm grade), HD-2D Style Skill, HD-2D Tenets (pixel actors, 3D stage, DoF, warm theatrical keys), Pixel Art Style Skill, 16-bit Notes, Even UV Texel Density, Retro 16-bit Style Skill, 8-bit Constraints (+3 more)

### Community 19 - "Realism & Photogrammetry"
Cohesion: 0.17
Nodes (11): PBR Value Reference, Skin Subsurface Settings, Albedo Extraction (delighting), Photogrammetry Scan Cleanup, Scan Retopology & Bake Path, AAA Asset Checklist, Cinematic vs Game Realism, High-Poly to Low-Poly Bake Workflow (+3 more)

### Community 20 - "Export Pipeline"
Cohesion: 0.18
Nodes (13): Engine Import, First Import Test Checklist, Godot 4 Import, Unity Import, Animation Export, Delivery Documentation Template, Export Pipeline, Export Verification Matrix (+5 more)

### Community 21 - "QA & MCP Screenshots"
Cohesion: 0.21
Nodes (12): QA Verdict Template, Required Screenshot Angles, Defect Severity Levels (Blocker/Major/Minor/Note), QA Review Skill, QA Workflow (screenshot, checklists, defects, verdict), QA Verdict (SHIP / SHIP WITH NOTES / NO-SHIP), Reference Image MCP Loop, ahujasid/blender-mcp (+4 more)

### Community 22 - "Unity & Unreal Export"
Cohesion: 0.21
Nodes (11): Unity Import Checklist, Unity Export Skill, Unity LODs & Collision, Unity Pre-Flight, Unity Transform Defaults (1 unit = 1m), UCX Collision Naming, Unreal Import Checklist, FBX Defaults (Static) (+3 more)

### Community 23 - "Anime Cel Style"
Cohesion: 0.21
Nodes (10): Anime Proportion Notes, Hair as Masses, Not Strands, Cel Shader Setup, Diffuse to ColorRamp Constant 2-4 Stops, Anime Style Skill, Flat Tonal Regions (2-4 value steps), Hard Shadow Terminators, Solidify Inverted Hull Outline (+2 more)

### Community 24 - "Environment Art & Mood"
Cohesion: 0.18
Nodes (12): Cozy Palette, Gritty Materials, Dark / Gritty Mood, Architecture Standard Dimensions, Environment Artist, Game Optimization (instancing, LODs, trim sheets), Grid Standards, Kit Piece Categories (+4 more)

### Community 25 - "Yangyue Health Vacation Flyer"
Cohesion: 0.26
Nodes (12): Scheduled Booking, Escort and Hospital Shuttle for Checkup, Yangyue Health Vacation Promotional Flyer (秧悅健康假期), Free Organic Herb Healing Activities, HRV Autonomic Nervous System / Mind-Body Balance Test, Hualien Tzu Chi Hospital (花蓮慈濟醫院), Exclusive Organic Herb Steam Room, 2 Days 1 Night Rosemary Premium Room Package (NT$6,980, breakfast), 3 Days 2 Nights Healing Vacation Package (NT$12,900, breakfast + 2x HRV tests) (+4 more)

### Community 26 - "Herb Wellness Research Claims"
Cohesion: 0.27
Nodes (11): BMC Public Health vacation study, Brooks B. Gump (Syracuse University) vacation study, Cardiovascular Risk -30% (心血管風險), Decision Performance +8% (決策績效), Deep Sleep Repair (深度睡眠修復), Gaeavilla Resort (秧悅美地度假酒店), Gaeavilla Organic Herb Seven-Sense Wellness Experience (flyer), Health Net: Health Benefits of Vacations (+3 more)

### Community 27 - "Rigging & Mechanical Rigs"
Cohesion: 0.22
Nodes (11): Constraint-First Approach, Mechanical Rig Reference, Empty Control Hierarchy (CTRL_), Gear Ratio Driver, Armature/Bone Naming Convention, Rig Constraints Table, Drivers, Facial Rigs (Bone/Shape Key/Hybrid) (+3 more)

### Community 28 - "Found Footage Horror"
Cohesion: 0.22
Nodes (10): Diegetic Zoom, Flashlight Motivation, Found Footage Camera, Whip Pans, Chroma Offset, Tracking Tears, VHS Comp Cues, Analog / Found Footage Horror Skill (+2 more)

### Community 29 - "Body Horror & Dystopia"
Cohesion: 0.18
Nodes (11): Mundane Spaces Made Wrong, Dystopia vs Utopia, Dystopia: Surveillance, Barriers, Propaganda, Uncanny Too-Perfect Utopia, Bleached Palette, Rust, Tarp Shelters, Wasteland, Apocalypse Lanes (Wasteland, Zombie, Alien Invasion, Dystopia, Utopia, Post-human), Anatomy Almost-Right Then Broken (+3 more)

### Community 30 - "Compositing & Grading"
Cohesion: 0.24
Nodes (11): Delivery Outputs, AgX View Transform-Aware Grading, Compositing, Grade Rules, Multilayer EXR, OUT_Beauty_[Shot] Output Naming, Dreamcore Cues, Childhood Objects Oversized or Abandoned (+3 more)

### Community 31 - "Creature Anatomy"
Cohesion: 0.18
Nodes (11): Quadruped Skeleton Landmarks, Anatomy Grounding, Asset Pipeline (../references/asset-pipeline.md), Bone Structure Planning, Creature Artist, Creature Workflow (Reference to Animation Test), Hybrid Creatures (Bio/Mech), Movement Logic (+3 more)

### Community 32 - "LOD Pipeline & Greebles"
Cohesion: 0.22
Nodes (10): COL_Greebles Collection Structure, Greeble Patterns, Greeble Scatter Rules, Reusable Greeble Library, LOD Typical Budgets, LOD Generation Methods (decimate, manual retopo, delete interiors, bake normals), LOD Naming (SM_Asset_LODn, COL_LODs_[Asset]), LOD Pipeline Skill (+2 more)

### Community 33 - "Lookdev Workflow"
Cohesion: 0.27
Nodes (8): Lookdev Checklist, Lookdev Rig, COL_Lookdev_Lights / CAM_Lookdev_* Collections, Gap List, HDRI Studio Rig, Lookdev Skill, Lookdev Loop (Clay → Materials → Light → Screenshot → Gap List), COL_Physics_[Shot] Collection

### Community 34 - "Procedural Modeling"
Cohesion: 0.20
Nodes (8): Procedural Building Generation, Pipe/Cable Networks, Procedural Modeling Skill, Procedural Workflow (Define Params -> Build -> Validate -> Realize/Bake -> Optimize -> Export), Procedural Road Systems, Procedural Rock Generation, Sci-Fi Panel Arrays, LOD Guidelines

### Community 35 - "Scene Assembly"
Cohesion: 0.24
Nodes (10): Performance Checks, Camera Naming CAM_[Shot]_[Number], Scene Collection Template, Linking & Overrides, Library Override, Collection Structure (COL_*), Layout Rules, Linking Strategy (+2 more)

### Community 36 - "Retopology"
Cohesion: 0.22
Nodes (10): Topology Checks, Topology Level Decision Matrix, Game vs Cinematic Topology, Optimization Without Quality Loss, Edge Loop Rules, Retopology Validation Checklist, Retopology Methods, Shrinkwrap Retopo Setup (+2 more)

### Community 37 - "Flying & Quadruped Creatures"
Cohesion: 0.22
Nodes (10): Flight Pose Reference, Flying Creatures, Membrane Topology (span-wise loops), Wing Anatomy (modified forelimbs), Wing Rigging (3-5 bones, IK at tip), Mass Distribution (predator vs prey), Polycount Zones, Quadruped Anatomy (+2 more)

### Community 38 - "Mutation Cues"
Cohesion: 0.22
Nodes (9): Asymmetry, Extra Joints, Mutation Cues, Surgical Seams, Horror Bodies, Mutant/Beast, Vampire, Werewolf (+1 more)

### Community 39 - "Character Face Topology"
Cohesion: 0.28
Nodes (8): Expression Loop Requirements, Face Pole Placement, Facial Topology, Animation-Ready Requirements, Character Artist Skill, Edge Loop Strategy, Hair Approaches, Style Integration

### Community 40 - "Polycount & Texel Budgets"
Cohesion: 0.25
Nodes (9): Pixel-Grid UV Alignment, Texel Rules, Pivot Rules, Prop Tiers & Budgets, Wear Map Priority, PSX Horror Budgets, Polycount Budgets, Style Budget Modifiers (+1 more)

### Community 41 - "Comic Book Ink Style"
Cohesion: 0.25
Nodes (9): Baked AO in Graphic Cavities, ColorRamp 2-3 Tone Prints, Compositor Halftone Overlay, Ink & Tone, Comic Book Style, Strong Contour / Crease Support, High Contrast Lighting for Ink Read, Limited Screentone / Hatch Language (+1 more)

### Community 42 - "Godot Export"
Cohesion: 0.31
Nodes (8): Godot Import Checklist, Godot Export skill, AN_[Clip] Animation Clips, Clean Node Hierarchy, COL_/UCX_ Collision Naming, Godot Pre-Flight (asset-optimization PASS, apply transforms, Y-up), Principled BSDF to GLTF PBR, Verify in Godot

### Community 43 - "Qiuyue Retreat Brochure"
Cohesion: 0.31
Nodes (9): Care services: dedicated caregivers, personal menus, health records, herbal therapy, muscle-strength courses, 續航療癒力 (Continued Healing Power, 1+1>2 synergy), Healing environment: good sunlight, air, water, soil, p2.jpg: From Treatment to Restorative Retreat (Qiuyue brochure page), Labyrinth healing garden and lawn (aerial view), 國際觀光醫療暨健康旅遊 合作備忘錄 (International Medical Tourism & Health Travel MOU), Patient testimonials (lung adenocarcinoma, Parkinson's, brain cancer, breast cancer, bowel injury, chronic gastric disease), Post-treatment health recuperation (醫療過後健康調養) (+1 more)

### Community 44 - "Wellness Testimonials"
Cohesion: 0.42
Nodes (8): Chairman Liu's Daily Exercise Program at Gaeavilla, Indonesian Chairman Liu: 5.8cm Lung Cancer with Bone/Lymph Metastasis Recovery Case, Professional Fitness Coach Muscle Training Course, Gaeavilla (秧悅), Hualien Tzu Chi Hospital Medical Team (花蓮慈濟醫療團隊), Physician Consultation with Residents, My Journey at Gaeavilla - 10 Heartfelt Stories (我在秧悅的日子 - 10位見證人), Parkinson's Patient: No Cane After 2 Months of Integrated Treatment

### Community 45 - "Character Archetypes"
Cohesion: 0.25
Nodes (6): Role Kits, Cybernetic, Mecha, Robot/Android, Sci-Fi Bodies, Character Archetypes Skill

### Community 46 - "Metroidvania & Roguelike"
Cohesion: 0.25
Nodes (6): Map Icons Match Geo Landmarks, Module Kits, Consistent Secret Wall Language, Standardized Door Sockets, Genre: Metroidvania / Roguelike Skill, POI Icons Match Geo

### Community 47 - "Racing & Sports"
Cohesion: 0.25
Nodes (6): Silhouette Mountains/Towers per Region, Aggressive Stadium LODs, Billboards as Landmarks, High Contrast Curbs, Speed Readability, Genre: Racing / Sports Skill

### Community 48 - "Destruction Physics"
Cohesion: 0.25
Nodes (8): Alembic / Mesh Sequence Export, Breakable Constraints, Destruction Pipeline, Pre-fracture (Cell Fracture), Passive World Colliders (floors/walls), Rigid Body Presets, Baked Simulation Cache, Sim Bake Checklist

### Community 49 - "Blender MCP Protocol"
Cohesion: 0.29
Nodes (8): Blender MCP Integration Rules, MCP Execution Protocol, Scene Organization (COL_ hierarchy), Non-Destructive Defaults, MCP Agent Protocol, Collection Hierarchy, Collision Naming (UCX/UBX), Naming Conventions

### Community 50 - "Blender Director Workflow"
Cohesion: 0.25
Nodes (7): Analysis Framework, Blender Director Skill, Decision Trees, Director Workflow (Analyze-Plan-Brief-Delegate-Execute-Validate-Deliver), Multi-Skill Workflows, Production Brief Template, Reference Image Workflow

### Community 51 - "Environment Composition"
Cohesion: 0.25
Nodes (8): Environment Composition, Foreground/Midground/Background Layers, Leading Lines, Modular Scene Assembly, Negative Space, Rule of Thirds, Value Hierarchy, Composition Guidelines

### Community 52 - "Modular Kit Design"
Cohesion: 0.29
Nodes (8): Kit Validation (0.001m gap tolerance), Minimum Viable Kit, Modular Kit Design, Snap Point Convention, Shared 2048 Trim Sheet Layout, Variation Without Unique Geo, Modular Kit Workflow, Batch Export (Modular Kits)

### Community 53 - "Cartoon & Chibi Proportions"
Cohesion: 0.33
Nodes (7): Cartoon Shape Language, Cartoon Style Skill, Body Proportions, Realistic 8-Head Proportion, Proportion Standards (head units), Chibi Proportions (2-4 heads), Chibi Style Skill

### Community 54 - "Collision Proxies"
Cohesion: 0.33
Nodes (6): Collider Recipes, Collider Types (box, capsule, sphere, convex hull, UCX), Collision Proxy Skill, Collision Validation Checklist, Unreal UCX Naming, Unity Collider Notes

### Community 55 - "Noir Lighting"
Cohesion: 0.29
Nodes (6): Noir Lighting, Venetian Blind Gobos, Wet Asphalt Reflection Plane, Negative Fill, Noir Style Skill, Costume Readable in Silhouette

### Community 56 - "Prop Artist & Kitbash"
Cohesion: 0.38
Nodes (7): Everyday Prop Checklist, Kitbash 0.05m Module Grid, Kitbash Library Spec, Kitbash Rules (SM_KB_ naming, modular grid), Prop Artist Skill, Collision Planning Phase, Prefix Standards (COL_, SM_, MAT_, T_, ...)

### Community 57 - "Universal Asset Pipeline"
Cohesion: 0.29
Nodes (6): Real-World Scale Verification, Pipeline by Asset Type, Silhouette Review Phase, Universal Asset Pipeline, MCP Phase Plan, Reference Analysis Template

### Community 58 - "Facial Retopology"
Cohesion: 0.29
Nodes (7): Facial Retopology, Facial Loop Targets, Mouth Corner Loop, Facial Pole Strategy, Facial Validation Poses, Pole Management, Deformation Test Poses

### Community 59 - "Humanoid Rig & Weights"
Cohesion: 0.29
Nodes (7): Humanoid Rig, IK Setup with Pole Targets, Required Bones (Minimum Game), Twist Bones, Weight Paint Order, Bone Hierarchy, Weight Painting (max 4 influences)

### Community 60 - "Biome Cheatsheet"
Cohesion: 0.29
Nodes (7): Arctic (long blues, snow), Biome Cheatsheet, Desert (heat haze, dust), Floating Islands (cliff undersides, mist), Jungle (canopy, god rays), Underground (practical lamps, wet rock), Underwater (caustics, particulate)

### Community 61 - "Blender MCP Server Config"
Cohesion: 0.29
Nodes (6): BLENDER_HOST, BLENDER_PORT, DISABLE_TELEMETRY, uvx, blender, blender-mcp

### Community 62 - "Wellness Poster & Yoga"
Cohesion: 0.38
Nodes (6): Blank Cream Text Panel (layout placeholder), Outdoor Yoga Scene (couple in triangle pose by pond under autumn cypress trees), Wellness Promotional Poster (p1), Slogan: 把健康交給慈濟醫院 把康養交給秧悅美地, Tzu Chi Hospital (慈濟醫院), Yangyue Meidi (秧悅美地) wellness community

### Community 63 - "Open World Landmarks"
Cohesion: 0.33
Nodes (3): Color Temperature Shift per Biome, Open World Landmarks, Genre: Open World / Sandbox Skill

### Community 64 - "Manga Value Design"
Cohesion: 0.40
Nodes (5): Manga Value Design, Grayscale Value-First Design, Manga Style Skill, Screentone / Hatch Texture, Speed Lines

### Community 65 - "Set Dressing"
Cohesion: 0.47
Nodes (4): Density Map, Story Cluster Method, Horror / Sparse Set Dressing, Set Dressing Skill

### Community 66 - "Grade Presets"
Cohesion: 0.33
Nodes (6): Archviz Clean Grade, Cinematic Cool Grade, Grade Presets (Starting Points), Horror Sick Grade, Neon Night Grade, Neutral Product Grade

### Community 67 - "Cozy Mood"
Cohesion: 0.33
Nodes (6): Clutter = Comfort, Not Hazard, Cozy / Wholesome Mood, Cameras at Friendly Eye Height, Rounded Prop Language, Warm Keys / Soft Fill Lighting, Camera Path Validation (1.6m eye height)

### Community 68 - "Fantasy Ancestries"
Cohesion: 0.40
Nodes (5): Dwarf, Elf, Fairy, Fantasy Ancestries, Orc/Goblin

### Community 69 - "Apocalypse & Biome Routers"
Cohesion: 0.40
Nodes (4): Apocalypse / Dystopia Worlds Skill, Collapse Language (Scavenged, Faded Brands, Improvised Repairs), Biome Worlds Skill, Pack Routers

### Community 70 - "Skill Routing Reference"
Cohesion: 0.40
Nodes (4): Routing by Engine Target, Routing by Production Phase, Skill Routing Reference, Style + Discipline Matrix

### Community 71 - "Engine Collision Naming"
Cohesion: 0.50
Nodes (5): COL_ prefix (Unity/Godot collision), Engine Collision Naming, UCX_SM_Name_## (Unreal collision), Unreal Engine 5 Import, Collision Export (SM_Asset_COL)

### Community 72 - "Historical Worlds"
Cohesion: 0.67
Nodes (4): Military Eras Kit Matching, Period Materials Cheat Sheet, Historical Era Groups (Western, Pirate, Samurai, Viking, Ancient, Victorian, Modern, Military), Historical Worlds Skill

### Community 73 - "Beauty Pass Stack"
Cohesion: 0.50
Nodes (4): Recommended Pass Stack, Beauty Stack (Default), Glare (fog glow / streaks), Vignette

### Community 74 - "Render Pass Presets"
Cohesion: 0.67
Nodes (3): Cryptomatte Object/Material, Mist Pass, Recommended Render Passes

## Ambiguous Edges - Review These
- `Horror Polycount Approach` → `LOD Pipeline Skill`  [AMBIGUOUS]
  .claude/skills/horror-style/SKILL.md · relation: conceptually_related_to
- `Hand-Painted Texture Workflow` → `ORM Packing (R=AO, G=Roughness, B=Metallic)`  [AMBIGUOUS]
  .claude/skills/stylized-style/SKILL.md · relation: conceptually_related_to
- `Voxel Materials (flat colors, nearest-neighbor, atlas)` → `Affine Texture Warping`  [AMBIGUOUS]
  .claude/skills/voxel-style/SKILL.md · relation: conceptually_related_to
- `Simplified Collision Meshes` → `Silhouette Protection`  [AMBIGUOUS]
  .claude/skills/physics-sim/SKILL.md · relation: conceptually_related_to
- `Realize Before Game Export Decision` → `Sim Bake Checklist`  [AMBIGUOUS]
  .claude/skills/physics-sim/references/sim-bake-checklist.md · relation: conceptually_related_to
- `Cardiovascular Risk -30% (心血管風險)` → `Brooks B. Gump (Syracuse University) vacation study`  [AMBIGUOUS]
  tex/p6.jpg · relation: cites
- `Decision Performance +8% (決策績效)` → `Health Net: Health Benefits of Vacations`  [AMBIGUOUS]
  tex/p6.jpg · relation: cites
- `Stress -44% (nature vacation)` → `BMC Public Health vacation study`  [AMBIGUOUS]
  tex/p6.jpg · relation: cites

## Knowledge Gaps
- **373 isolated node(s):** `BLENDER_HOST`, `BLENDER_PORT`, `DISABLE_TELEMETRY`, `uvx`, `blender-mcp` (+368 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 438 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Skill Routing Table` connect `Routing Hub & Pixel Styles` to `Rendering & Visual Match`, `Materials & Stylized Craft`, `Lighting & Horror Styles`, `Fantasy, RPG & Folk`, `Animation & Simulation`, `Low-Poly, Voxel & Console Eras`, `Hard Surface, Shooter & Stealth`, `VFX, Action & Surreal`, `Sculpting, UV & Textures`, `Camera, Archviz & Brutalism`, `Vehicles & Retro-Futurism`, `Hair & Painterly Styles`, `Asset Optimization & Modeling`, `Vegetation & Booth Viewer`, `Geometry Nodes Systems`, `Soulslike & Survival`, `Strategy Sim & Isometric`, `Realism & Photogrammetry`, `Export Pipeline`, `QA & MCP Screenshots`, `Unity & Unreal Export`, `Anime Cel Style`, `Environment Art & Mood`, `Rigging & Mechanical Rigs`, `Found Footage Horror`, `Body Horror & Dystopia`, `Compositing & Grading`, `Creature Anatomy`, `LOD Pipeline & Greebles`, `Lookdev Workflow`, `Procedural Modeling`, `Scene Assembly`, `Retopology`, `Character Face Topology`, `Comic Book Ink Style`, `Godot Export`, `Character Archetypes`, `Metroidvania & Roguelike`, `Racing & Sports`, `Blender Director Workflow`, `Cartoon & Chibi Proportions`, `Collision Proxies`, `Noir Lighting`, `Prop Artist & Kitbash`, `Open World Landmarks`, `Manga Value Design`, `Set Dressing`, `Cozy Mood`, `Apocalypse & Biome Routers`, `Skill Routing Reference`, `Historical Worlds`?**
  _High betweenness centrality (0.641) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Skill Routing Table` (e.g. with `Skill Routing Reference` and `Blender Modeler Skill`) actually correct?**
  _`Skill Routing Table` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `BLENDER_HOST`, `BLENDER_PORT`, `DISABLE_TELEMETRY` to the rest of the system?**
  _373 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Rendering & Visual Match` be split into smaller, more focused modules?**
  _Cohesion score 0.057624113475177305 - nodes in this community are weakly interconnected._
- **Why does `Environment Artist` connect `Environment Art & Mood` to `Lighting & Horror Styles`, `Fantasy, RPG & Folk`, `Low-Poly, Voxel & Console Eras`, `Hard Surface, Shooter & Stealth`, `VFX, Action & Surreal`, `Sculpting, UV & Textures`, `Camera, Archviz & Brutalism`, `Vehicles & Retro-Futurism`, `Vegetation & Booth Viewer`, `Geometry Nodes Systems`, `Soulslike & Survival`, `Strategy Sim & Isometric`, `Routing Hub & Pixel Styles`, `Creature Anatomy`, `Procedural Modeling`, `Scene Assembly`, `Metroidvania & Roguelike`, `Racing & Sports`, `Environment Composition`, `Modular Kit Design`, `Open World Landmarks`, `Set Dressing`, `Apocalypse & Biome Routers`, `Historical Worlds`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Horror Polycount Approach` and `LOD Pipeline Skill`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Hand-Painted Texture Workflow` and `ORM Packing (R=AO, G=Roughness, B=Metallic)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._