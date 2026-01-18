# Datasets structure
In one folder:
- *.pbqpgraph - initial graph
- *.solution - solution from llvm with timings
- *.solution-gpu - solution from the GPU solver

# Convert dataset
When `solvers-comparator.py` ends its execution, it creates .csv file.
In order to convert it to exel use:
```bash
ssconvert dataset-gpu-results.csv dataset-gpu-results.xlsx
```

# Results
## Fast configuration
Pipeline configuration:
```cpp
// Loop with only R0 and R1 reductions
PM.addLoopStart(Condition_t{new LoopConditionHandler});
PM.addPass(Pass_t{new R0Reduction}, "R0");
PM.addPass(Pass_t{new R1Reduction}, "R1");
PM.addPass(Pass_t{new R1Reduction}, "R1");
PM.addPass(Pass_t{new R0Reduction}, "R0");
PM.addPass(Pass_t{new CleanUpPass}, "Clean up");
PM.addPass(Pass_t{new GraphChangeChecker}, "Condition checker");
PM.addLoopEnd();
// Loop with RN reductions
PM.addLoopStart(Condition_t{new LoopConditionHandler});
PM.addPass(Pass_t{new RNReduction}, "RN");
PM.addPass(Pass_t{new R0Reduction}, "R0");
PM.addPass(Pass_t{new R1Reduction}, "R1");
PM.addPass(Pass_t{new R1Reduction}, "R1");
PM.addPass(Pass_t{new R0Reduction}, "R0");
PM.addPass(Pass_t{new CleanUpPass}, "Clean up");
PM.addPass(Pass_t{new GraphChangeChecker}, "Condition checker");
PM.addLoopEnd();
```

RN: MaxNumOfCombinations = 8192ul

### LLVM files
Better solutions: 325/996
Worse solutions: 325/996
Faster pure solutions: 6/996
Longest tests:
- 891_ModuloSchedule.cpp._ZN4llvm29PeelingModuloScheduleExpander18filterInstructionsEPNS_17MachineBasicBlockEi.0
- 903_DomPrinter.cpp._ZN4llvm31DOTGraphTraitsViewerWrapperPassINS_28PostDominatorTreeWrapperPassELb1EPNS_17PostDominatorTreeEN12_GLOBAL__N_153LegacyPostDominatorTreeWrapperPassAnalysisGraphTraitsEE13runOnFunctionERNS_8FunctionE.0
- 634_SSAContext.cpp._ZNK4llvm17GenericSSAContextINS_8FunctionEE14printAsOperandEPKNS_10BasicBlockE.0
- 275_CoroSplit.cpp._ZL19markCoroutineAsDoneRN4llvm9IRBuilderINS_14ConstantFolderENS_24IRBuilderDefaultInserterEEERKNS_4coro5ShapeEPNS_5ValueE.0
- 503_StackColoring.cpp._ZSt23__merge_adaptive_resizeIPN4llvm9SlotIndexElS2_N9__gnu_cxx5__ops15_Iter_less_iterEEvT_S6_S6_T0_S7_T1_S7_T2_.0
- 501_HotColdSplitting.cpp._ZN4llvm16HotColdSplitting18outlineColdRegionsERNS_8FunctionEb.0
- 444_Record.cpp._ZNK4llvm9TypedInit9getCastToEPKNS_5RecTyE.0

### Opencl files
Better solutions: 174/406
Worse solutions: 59/406
Faster pure solutions: 0/996

## More percise configuration
RN: MaxNumOfCombinations = 24576ul

### Opencl files
Better solutions: 174/406
Worse solutions: 59/406
Faster pure solutions: 0/996