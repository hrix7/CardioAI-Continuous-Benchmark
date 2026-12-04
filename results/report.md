# Verified synthetic experiment

Educational engineering benchmark. No clinical validity is claimed.

Generated from `config.json` by `pipeline.py`. Metrics are computed, never hand-entered.

```json
{
  "experiments": [
    {
      "cv_baseline_class_means_training_only": [
        0.02846532104514196,
        0.1619375441582662
      ],
      "cv_baseline_in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "cv_baseline_method": "Nearest training-class mean of coefficient of variation alone; no holdout tuning; exact ties choose class 0.",
      "cv_baseline_noise_shift": {
        "accuracy": 0.575,
        "balanced_accuracy": 0.575,
        "confusion_matrix_rows_true": [
          [
            6,
            34
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 6,
            "recall": 0.15,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5405405405405406,
            "predicted_count": 74,
            "recall": 1.0,
            "specificity": 0.15,
            "support": 40
          }
        ]
      },
      "in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 1,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 101729,
          "upper": 1
        },
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "majority_baseline": {
        "accuracy": 0.5,
        "balanced_accuracy": 0.5,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            40,
            0
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 0.5,
            "predicted_count": 80,
            "recall": 1.0,
            "specificity": 0.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": null,
            "predicted_count": 0,
            "recall": 0.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "model": [
        [
          0.09520143260170408,
          0.1349127166028861
        ],
        [
          0.06934728113872406,
          0.09834448285642335
        ],
        [
          [
            -0.9623464750270672,
            -0.9588254932405906
          ],
          [
            0.9623464750270673,
            0.9588254932405906
          ]
        ]
      ],
      "noise_shift": {
        "accuracy": 0.6,
        "balanced_accuracy": 0.6,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 0.5375,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 201729,
          "upper": 0.6625
        },
        "confusion_matrix_rows_true": [
          [
            8,
            32
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 8,
            "recall": 0.2,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5555555555555556,
            "predicted_count": 72,
            "recall": 1.0,
            "specificity": 0.2,
            "support": 40
          }
        ]
      },
      "noise_shift_sorted_order_probe": {
        "cohort": "noise_shift",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.2583230424652657,
        "mean_sorted_normalized_rmssd": 0.033836264340113796,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 0.6,
          "balanced_accuracy": 0.6,
          "confusion_matrix_rows_true": [
            [
              8,
              32
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 8,
              "recall": 0.2,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5555555555555556,
              "predicted_count": 72,
              "recall": 1.0,
              "specificity": 0.2,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": -0.45,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": -0.38750000000000007,
          "pairing_by_class": [
            {
              "equal_correctness": 9,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 31,
              "subjects": 40
            },
            {
              "equal_correctness": 40,
              "label": 1,
              "original_only_correct": 0,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 501729,
          "upper": -0.325
        },
        "sorted_order": {
          "accuracy": 0.9875,
          "balanced_accuracy": 0.9875,
          "confusion_matrix_rows_true": [
            [
              39,
              1
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 39,
              "recall": 0.975,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.975609756097561,
              "predicted_count": 41,
              "recall": 1.0,
              "specificity": 0.975,
              "support": 40
            }
          ]
        }
      },
      "permutation_controls": {
        "in_distribution": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        },
        "noise_shift": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 5,
                  "both_wrong": 30,
                  "label": 0,
                  "original_only_correct": 3,
                  "permuted_only_correct": 2,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 0.5875,
                "balanced_accuracy": 0.5875,
                "confusion_matrix_rows_true": [
                  [
                    7,
                    33
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 7,
                    "recall": 0.175,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.547945205479452,
                    "predicted_count": 73,
                    "recall": 1.0,
                    "specificity": 0.175,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.012499999999999956,
              "prediction_disagreements": 5,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 6,
                  "both_wrong": 29,
                  "label": 0,
                  "original_only_correct": 2,
                  "permuted_only_correct": 3,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 0.6125,
                "balanced_accuracy": 0.6125,
                "confusion_matrix_rows_true": [
                  [
                    9,
                    31
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 9,
                    "recall": 0.225,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5633802816901409,
                    "predicted_count": 71,
                    "recall": 1.0,
                    "specificity": 0.225,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": -0.012500000000000067,
              "prediction_disagreements": 5,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 5,
                  "both_wrong": 29,
                  "label": 0,
                  "original_only_correct": 3,
                  "permuted_only_correct": 3,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 0.6,
                "balanced_accuracy": 0.6,
                "confusion_matrix_rows_true": [
                  [
                    8,
                    32
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 8,
                    "recall": 0.2,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5555555555555556,
                    "predicted_count": 72,
                    "recall": 1.0,
                    "specificity": 0.2,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 6,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        }
      },
      "reversal_controls": {
        "in_distribution": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          }
        },
        "noise_shift": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 0.6,
            "balanced_accuracy": 0.6,
            "confusion_matrix_rows_true": [
              [
                8,
                32
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 8,
                "recall": 0.2,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5555555555555556,
                "predicted_count": 72,
                "recall": 1.0,
                "specificity": 0.2,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 0.6,
            "balanced_accuracy": 0.6,
            "confusion_matrix_rows_true": [
              [
                8,
                32
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 8,
                "recall": 0.2,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5555555555555556,
                "predicted_count": 72,
                "recall": 1.0,
                "specificity": 0.2,
                "support": 40
              }
            ]
          }
        }
      },
      "rmssd_baseline": {
        "class_means_training_only": [
          0.04061751932058517,
          0.22920791388518702
        ],
        "in_distribution": {
          "accuracy": 1.0,
          "balanced_accuracy": 1.0,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "method": "Nearest training-class mean of normalized RMSSD alone; no holdout fitting/tuning. Exact ties choose class 0; generator labels are not diagnoses.",
        "noise_shift": {
          "accuracy": 0.6,
          "balanced_accuracy": 0.6,
          "confusion_matrix_rows_true": [
            [
              8,
              32
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 8,
              "recall": 0.2,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5555555555555556,
              "predicted_count": 72,
              "recall": 1.0,
              "specificity": 0.2,
              "support": 40
            }
          ]
        }
      },
      "seed": 1729,
      "sorted_order_probe": {
        "cohort": "in_distribution",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.130145530370877,
        "mean_sorted_normalized_rmssd": 0.016380059841753045,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 1.0,
          "balanced_accuracy": 1.0,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": 0.25,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": 0.32499999999999996,
          "pairing_by_class": [
            {
              "equal_correctness": 40,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 0,
              "subjects": 40
            },
            {
              "equal_correctness": 14,
              "label": 1,
              "original_only_correct": 26,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 401729,
          "upper": 0.3875
        },
        "sorted_order": {
          "accuracy": 0.675,
          "balanced_accuracy": 0.675,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              26,
              14
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 0.6060606060606061,
              "predicted_count": 66,
              "recall": 1.0,
              "specificity": 0.35,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 14,
              "recall": 0.35,
              "specificity": 1.0,
              "support": 40
            }
          ]
        }
      },
      "training_resample_sensitivity": {
        "in_distribution": {
          "maximum": 1.0,
          "mean": 1.0,
          "minimum": 1.0,
          "q025": 1.0,
          "q975": 1.0
        },
        "method": "Class-stratified training-subject bootstrap with refitted normalization and centroids; fixed holdout cohorts. Descriptive resampled-model sensitivity, not a calibrated confidence interval or cohort-sampling uncertainty; no model selection.",
        "noise_shift": {
          "maximum": 0.6375,
          "mean": 0.600625,
          "minimum": 0.5625,
          "q025": 0.5625,
          "q975": 0.6375
        },
        "replicates": 100,
        "seed": 301729
      }
    },
    {
      "cv_baseline_class_means_training_only": [
        0.027856955633989263,
        0.14949525696964147
      ],
      "cv_baseline_in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "cv_baseline_method": "Nearest training-class mean of coefficient of variation alone; no holdout tuning; exact ties choose class 0.",
      "cv_baseline_noise_shift": {
        "accuracy": 0.525,
        "balanced_accuracy": 0.525,
        "confusion_matrix_rows_true": [
          [
            2,
            38
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 2,
            "recall": 0.05,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5128205128205128,
            "predicted_count": 78,
            "recall": 1.0,
            "specificity": 0.05,
            "support": 40
          }
        ]
      },
      "in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 1,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 102718,
          "upper": 1
        },
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "majority_baseline": {
        "accuracy": 0.5,
        "balanced_accuracy": 0.5,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            40,
            0
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 0.5,
            "predicted_count": 80,
            "recall": 1.0,
            "specificity": 0.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": null,
            "predicted_count": 0,
            "recall": 0.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "model": [
        [
          0.08867610630181537,
          0.12424515041319059
        ],
        [
          0.06456621124426333,
          0.09126866711582003
        ],
        [
          [
            -0.9419656116685932,
            -0.928217552704073
          ],
          [
            0.9419656116685933,
            0.928217552704073
          ]
        ]
      ],
      "noise_shift": {
        "accuracy": 0.5375,
        "balanced_accuracy": 0.5375,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 0.5,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 202718,
          "upper": 0.575
        },
        "confusion_matrix_rows_true": [
          [
            3,
            37
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 3,
            "recall": 0.075,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5194805194805194,
            "predicted_count": 77,
            "recall": 1.0,
            "specificity": 0.075,
            "support": 40
          }
        ]
      },
      "noise_shift_sorted_order_probe": {
        "cohort": "noise_shift",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.26229690991520754,
        "mean_sorted_normalized_rmssd": 0.03329839006919572,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 0.5375,
          "balanced_accuracy": 0.5375,
          "confusion_matrix_rows_true": [
            [
              3,
              37
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 3,
              "recall": 0.075,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5194805194805194,
              "predicted_count": 77,
              "recall": 1.0,
              "specificity": 0.075,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": -0.475,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": -0.4375,
          "pairing_by_class": [
            {
              "equal_correctness": 5,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 35,
              "subjects": 40
            },
            {
              "equal_correctness": 40,
              "label": 1,
              "original_only_correct": 0,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 502718,
          "upper": -0.3875
        },
        "sorted_order": {
          "accuracy": 0.975,
          "balanced_accuracy": 0.975,
          "confusion_matrix_rows_true": [
            [
              38,
              2
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 38,
              "recall": 0.95,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.9523809523809523,
              "predicted_count": 42,
              "recall": 1.0,
              "specificity": 0.95,
              "support": 40
            }
          ]
        }
      },
      "permutation_controls": {
        "in_distribution": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        },
        "noise_shift": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 3,
                  "both_wrong": 37,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 0.5375,
                "balanced_accuracy": 0.5375,
                "confusion_matrix_rows_true": [
                  [
                    3,
                    37
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 3,
                    "recall": 0.075,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5194805194805194,
                    "predicted_count": 77,
                    "recall": 1.0,
                    "specificity": 0.075,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 2,
                  "both_wrong": 37,
                  "label": 0,
                  "original_only_correct": 1,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 0.525,
                "balanced_accuracy": 0.525,
                "confusion_matrix_rows_true": [
                  [
                    2,
                    38
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 2,
                    "recall": 0.05,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5128205128205128,
                    "predicted_count": 78,
                    "recall": 1.0,
                    "specificity": 0.05,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.012499999999999956,
              "prediction_disagreements": 1,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 2,
                  "both_wrong": 37,
                  "label": 0,
                  "original_only_correct": 1,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 0.525,
                "balanced_accuracy": 0.525,
                "confusion_matrix_rows_true": [
                  [
                    2,
                    38
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 2,
                    "recall": 0.05,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5128205128205128,
                    "predicted_count": 78,
                    "recall": 1.0,
                    "specificity": 0.05,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.012499999999999956,
              "prediction_disagreements": 1,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        }
      },
      "reversal_controls": {
        "in_distribution": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          }
        },
        "noise_shift": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 0.5375,
            "balanced_accuracy": 0.5375,
            "confusion_matrix_rows_true": [
              [
                3,
                37
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 3,
                "recall": 0.075,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5194805194805194,
                "predicted_count": 77,
                "recall": 1.0,
                "specificity": 0.075,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 0.5375,
            "balanced_accuracy": 0.5375,
            "confusion_matrix_rows_true": [
              [
                3,
                37
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 3,
                "recall": 0.075,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5194805194805194,
                "predicted_count": 77,
                "recall": 1.0,
                "specificity": 0.075,
                "support": 40
              }
            ]
          }
        }
      },
      "rmssd_baseline": {
        "class_means_training_only": [
          0.03952797158438141,
          0.20896232924199978
        ],
        "in_distribution": {
          "accuracy": 0.9875,
          "balanced_accuracy": 0.9875,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              1,
              39
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 0.975609756097561,
              "predicted_count": 41,
              "recall": 1.0,
              "specificity": 0.975,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 39,
              "recall": 0.975,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "method": "Nearest training-class mean of normalized RMSSD alone; no holdout fitting/tuning. Exact ties choose class 0; generator labels are not diagnoses.",
        "noise_shift": {
          "accuracy": 0.5375,
          "balanced_accuracy": 0.5375,
          "confusion_matrix_rows_true": [
            [
              3,
              37
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 3,
              "recall": 0.075,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5194805194805194,
              "predicted_count": 77,
              "recall": 1.0,
              "specificity": 0.075,
              "support": 40
            }
          ]
        }
      },
      "seed": 2718,
      "sorted_order_probe": {
        "cohort": "in_distribution",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.1281472003875333,
        "mean_sorted_normalized_rmssd": 0.015769811350558813,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 1.0,
          "balanced_accuracy": 1.0,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": 0.2375,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": 0.3125,
          "pairing_by_class": [
            {
              "equal_correctness": 40,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 0,
              "subjects": 40
            },
            {
              "equal_correctness": 15,
              "label": 1,
              "original_only_correct": 25,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 402718,
          "upper": 0.375
        },
        "sorted_order": {
          "accuracy": 0.6875,
          "balanced_accuracy": 0.6875,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              25,
              15
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 0.6153846153846154,
              "predicted_count": 65,
              "recall": 1.0,
              "specificity": 0.375,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 15,
              "recall": 0.375,
              "specificity": 1.0,
              "support": 40
            }
          ]
        }
      },
      "training_resample_sensitivity": {
        "in_distribution": {
          "maximum": 1.0,
          "mean": 0.996375,
          "minimum": 0.9875,
          "q025": 0.9875,
          "q975": 1.0
        },
        "method": "Class-stratified training-subject bootstrap with refitted normalization and centroids; fixed holdout cohorts. Descriptive resampled-model sensitivity, not a calibrated confidence interval or cohort-sampling uncertainty; no model selection.",
        "noise_shift": {
          "maximum": 0.5375,
          "mean": 0.5263749999999999,
          "minimum": 0.5125,
          "q025": 0.5125,
          "q975": 0.5375
        },
        "replicates": 100,
        "seed": 302718
      }
    },
    {
      "cv_baseline_class_means_training_only": [
        0.02898790563282907,
        0.1618663874955769
      ],
      "cv_baseline_in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "cv_baseline_method": "Nearest training-class mean of coefficient of variation alone; no holdout tuning; exact ties choose class 0.",
      "cv_baseline_noise_shift": {
        "accuracy": 0.55,
        "balanced_accuracy": 0.55,
        "confusion_matrix_rows_true": [
          [
            4,
            36
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 4,
            "recall": 0.1,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5263157894736842,
            "predicted_count": 76,
            "recall": 1.0,
            "specificity": 0.1,
            "support": 40
          }
        ]
      },
      "in_distribution": {
        "accuracy": 1.0,
        "balanced_accuracy": 1.0,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 1,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 103141,
          "upper": 1
        },
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 1.0,
            "predicted_count": 40,
            "recall": 1.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "majority_baseline": {
        "accuracy": 0.5,
        "balanced_accuracy": 0.5,
        "confusion_matrix_rows_true": [
          [
            40,
            0
          ],
          [
            40,
            0
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 0.5,
            "predicted_count": 80,
            "recall": 1.0,
            "specificity": 0.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": null,
            "predicted_count": 0,
            "recall": 0.0,
            "specificity": 1.0,
            "support": 40
          }
        ]
      },
      "model": [
        [
          0.095427146564203,
          0.13486315659493406
        ],
        [
          0.07056610835237179,
          0.10158207987176086
        ],
        [
          [
            -0.9415177127185426,
            -0.9280553985029478
          ],
          [
            0.9415177127185423,
            0.9280553985029476
          ]
        ]
      ],
      "noise_shift": {
        "accuracy": 0.5375,
        "balanced_accuracy": 0.5375,
        "balanced_accuracy_bootstrap_95_percentile": {
          "lower": 0.5,
          "method": "Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.",
          "replicates": 400,
          "seed": 203141,
          "upper": 0.575
        },
        "confusion_matrix_rows_true": [
          [
            3,
            37
          ],
          [
            0,
            40
          ]
        ],
        "n_test_subjects": 80,
        "per_class": [
          {
            "label": 0,
            "precision": 1.0,
            "predicted_count": 3,
            "recall": 0.075,
            "specificity": 1.0,
            "support": 40
          },
          {
            "label": 1,
            "precision": 0.5194805194805194,
            "predicted_count": 77,
            "recall": 1.0,
            "specificity": 0.075,
            "support": 40
          }
        ]
      },
      "noise_shift_sorted_order_probe": {
        "cohort": "noise_shift",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.25899128731237203,
        "mean_sorted_normalized_rmssd": 0.03222416923251538,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 0.5375,
          "balanced_accuracy": 0.5375,
          "confusion_matrix_rows_true": [
            [
              3,
              37
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 3,
              "recall": 0.075,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5194805194805194,
              "predicted_count": 77,
              "recall": 1.0,
              "specificity": 0.075,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": -0.4875,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": -0.45000000000000007,
          "pairing_by_class": [
            {
              "equal_correctness": 3,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 37,
              "subjects": 40
            },
            {
              "equal_correctness": 39,
              "label": 1,
              "original_only_correct": 1,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 503141,
          "upper": -0.39999999999999997
        },
        "sorted_order": {
          "accuracy": 0.9875,
          "balanced_accuracy": 0.9875,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              1,
              39
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 0.975609756097561,
              "predicted_count": 41,
              "recall": 1.0,
              "specificity": 0.975,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 39,
              "recall": 0.975,
              "specificity": 1.0,
              "support": 40
            }
          ]
        }
      },
      "permutation_controls": {
        "in_distribution": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 1.0,
                "balanced_accuracy": 1.0,
                "confusion_matrix_rows_true": [
                  [
                    40,
                    0
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 1.0,
                    "predicted_count": 40,
                    "recall": 1.0,
                    "specificity": 1.0,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": 0.0,
              "prediction_disagreements": 0,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        },
        "noise_shift": {
          "cases": [
            {
              "correctness_pairing": [
                {
                  "both_correct": 3,
                  "both_wrong": 32,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 5,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "d9c031a47351a157ba9db5176fff56a8e0508b14f7e51ed79c92e85297c81fee",
              "metrics": {
                "accuracy": 0.6,
                "balanced_accuracy": 0.6,
                "confusion_matrix_rows_true": [
                  [
                    8,
                    32
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 8,
                    "recall": 0.2,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5555555555555556,
                    "predicted_count": 72,
                    "recall": 1.0,
                    "specificity": 0.2,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": -0.0625,
              "prediction_disagreements": 5,
              "seed": 91001
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 3,
                  "both_wrong": 35,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 2,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "fde60b782ccb95943a1e74b47f264839db4795f9c8acc4727b465e8a4bd6447c",
              "metrics": {
                "accuracy": 0.5625,
                "balanced_accuracy": 0.5625,
                "confusion_matrix_rows_true": [
                  [
                    5,
                    35
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 5,
                    "recall": 0.125,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5333333333333333,
                    "predicted_count": 75,
                    "recall": 1.0,
                    "specificity": 0.125,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": -0.025000000000000022,
              "prediction_disagreements": 2,
              "seed": 91002
            },
            {
              "correctness_pairing": [
                {
                  "both_correct": 3,
                  "both_wrong": 35,
                  "label": 0,
                  "original_only_correct": 0,
                  "permuted_only_correct": 2,
                  "subjects": 40
                },
                {
                  "both_correct": 40,
                  "both_wrong": 0,
                  "label": 1,
                  "original_only_correct": 0,
                  "permuted_only_correct": 0,
                  "subjects": 40
                }
              ],
              "index_order_sha256": "baffd46fe4e6ec7db05d7a473092df8c7889e9d24d91548180c766ed28752541",
              "metrics": {
                "accuracy": 0.5625,
                "balanced_accuracy": 0.5625,
                "confusion_matrix_rows_true": [
                  [
                    5,
                    35
                  ],
                  [
                    0,
                    40
                  ]
                ],
                "n_test_subjects": 80,
                "per_class": [
                  {
                    "label": 0,
                    "precision": 1.0,
                    "predicted_count": 5,
                    "recall": 0.125,
                    "specificity": 1.0,
                    "support": 40
                  },
                  {
                    "label": 1,
                    "precision": 0.5333333333333333,
                    "predicted_count": 75,
                    "recall": 1.0,
                    "specificity": 0.125,
                    "support": 40
                  }
                ]
              },
              "original_minus_permuted_balanced_accuracy": -0.025000000000000022,
              "prediction_disagreements": 2,
              "seed": 91003
            }
          ],
          "method": "Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation."
        }
      },
      "reversal_controls": {
        "in_distribution": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 1.0,
            "balanced_accuracy": 1.0,
            "confusion_matrix_rows_true": [
              [
                40,
                0
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 1.0,
                "predicted_count": 40,
                "recall": 1.0,
                "specificity": 1.0,
                "support": 40
              }
            ]
          }
        },
        "noise_shift": {
          "max_abs_feature_difference": 0.0,
          "method": "Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.",
          "original": {
            "accuracy": 0.5375,
            "balanced_accuracy": 0.5375,
            "confusion_matrix_rows_true": [
              [
                3,
                37
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 3,
                "recall": 0.075,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5194805194805194,
                "predicted_count": 77,
                "recall": 1.0,
                "specificity": 0.075,
                "support": 40
              }
            ]
          },
          "prediction_disagreements": 0,
          "reversed": {
            "accuracy": 0.5375,
            "balanced_accuracy": 0.5375,
            "confusion_matrix_rows_true": [
              [
                3,
                37
              ],
              [
                0,
                40
              ]
            ],
            "n_test_subjects": 80,
            "per_class": [
              {
                "label": 0,
                "precision": 1.0,
                "predicted_count": 3,
                "recall": 0.075,
                "specificity": 1.0,
                "support": 40
              },
              {
                "label": 1,
                "precision": 0.5194805194805194,
                "predicted_count": 77,
                "recall": 1.0,
                "specificity": 0.075,
                "support": 40
              }
            ]
          }
        }
      },
      "rmssd_baseline": {
        "class_means_training_only": [
          0.04058935897878875,
          0.22913695421107932
        ],
        "in_distribution": {
          "accuracy": 1.0,
          "balanced_accuracy": 1.0,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "method": "Nearest training-class mean of normalized RMSSD alone; no holdout fitting/tuning. Exact ties choose class 0; generator labels are not diagnoses.",
        "noise_shift": {
          "accuracy": 0.55,
          "balanced_accuracy": 0.55,
          "confusion_matrix_rows_true": [
            [
              4,
              36
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 4,
              "recall": 0.1,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 0.5263157894736842,
              "predicted_count": 76,
              "recall": 1.0,
              "specificity": 0.1,
              "support": 40
            }
          ]
        }
      },
      "seed": 3141,
      "sorted_order_probe": {
        "cohort": "in_distribution",
        "max_abs_cv_difference": 0.0,
        "mean_original_normalized_rmssd": 0.12719436906641476,
        "mean_sorted_normalized_rmssd": 0.017445586368673497,
        "method": "Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.",
        "original": {
          "accuracy": 1.0,
          "balanced_accuracy": 1.0,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              0,
              40
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 40,
              "recall": 1.0,
              "specificity": 1.0,
              "support": 40
            }
          ]
        },
        "paired_delta": {
          "lower": 0.2375,
          "method": "Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.",
          "original_minus_perturbed": 0.32499999999999996,
          "pairing_by_class": [
            {
              "equal_correctness": 40,
              "label": 0,
              "original_only_correct": 0,
              "perturbed_only_correct": 0,
              "subjects": 40
            },
            {
              "equal_correctness": 14,
              "label": 1,
              "original_only_correct": 26,
              "perturbed_only_correct": 0,
              "subjects": 40
            }
          ],
          "replicates": 400,
          "seed": 403141,
          "upper": 0.4
        },
        "sorted_order": {
          "accuracy": 0.675,
          "balanced_accuracy": 0.675,
          "confusion_matrix_rows_true": [
            [
              40,
              0
            ],
            [
              26,
              14
            ]
          ],
          "n_test_subjects": 80,
          "per_class": [
            {
              "label": 0,
              "precision": 0.6060606060606061,
              "predicted_count": 66,
              "recall": 1.0,
              "specificity": 0.35,
              "support": 40
            },
            {
              "label": 1,
              "precision": 1.0,
              "predicted_count": 14,
              "recall": 0.35,
              "specificity": 1.0,
              "support": 40
            }
          ]
        }
      },
      "training_resample_sensitivity": {
        "in_distribution": {
          "maximum": 1.0,
          "mean": 1.0,
          "minimum": 1.0,
          "q025": 1.0,
          "q975": 1.0
        },
        "method": "Class-stratified training-subject bootstrap with refitted normalization and centroids; fixed holdout cohorts. Descriptive resampled-model sensitivity, not a calibrated confidence interval or cohort-sampling uncertainty; no model selection.",
        "noise_shift": {
          "maximum": 0.6375,
          "mean": 0.549875,
          "minimum": 0.525,
          "q025": 0.525,
          "q975": 0.625
        },
        "replicates": 100,
        "seed": 303141
      }
    }
  ],
  "interpretation": "Synthetic regular versus irregular RR patterns. Labels are generator settings, not diagnoses. No clinical inference."
}
```

Result SHA-256: `90b38bcd6ef3b29a4ef6762659eb9a069f7f2e90b593097d72aeb27a9742f915`
