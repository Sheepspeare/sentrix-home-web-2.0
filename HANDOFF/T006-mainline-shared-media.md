# T006 主线集成与跨相册媒体共享

## 2026-12-01｜本地Q3同56题答评验收完成

578c6fb8 completed已核：新增4份评分、追加40题合18分，原36完整评分对象不变，原state/input/协议SHA保持；新4Judge HTTP200/6186Token/关思考温0max2048及请求SHA/响应ID唯一通过，QA0。原评分格式失败原包保留，未放宽JSON。

同56题定义SHA/选定答案fingerprint核齐，原始本地27/56=48.2143%、云23/56=41.0714%，44同/本地8升4降。云48有答卷有效分、8execution_status=timeout无答卷计错；本地56均有Judge分，含终止timeout的保存答卷，按答案实际评分。记录ModelServiceError本地19题/云0；本地正式accepted_score=null的19题原分保留，37确定22分，固定56上下界39.2857%–73.2143%。共同无服务错误37题本地22/云17分，30同6升1降；诊断子集不能当无偏完整能力分，不能全归量化。

本地QA2088HTTP（2069×200/18无状态/1×502）、已知77,846,293Token/19缺usage、150实际含图请求；健康探测8150/30,282Token单列，两验收时点快照不混QA。两侧Judge合94HTTP/113,511Token全200，含旧格式失败成本。完整paired56-acceptance.json只在100 /var/tmp/sentrix-model-code-retest-expanded-20261129/local-q3，本机local56-summary与RESULTS-local56.md及复测结论汇总.md。未声称已验原字节响应SHA或正式队列到交付时延。home1.8G/root3.3G可用，不迁删数据。Flash继续封存/119模型与其他实验保持，不新QA不自动1013。callback578c已reconciled，当前授权本地56收尾完成。


## 2026-12-01 04:49｜本地40答题结束，严格补4缺分

04911cb6失败已确认并非观察器误报：本地40题真实qa-terminal completed_with_errors/count40，worker46282已退出；原Judge terminal needs_review，scored_this_invocation37。原包HTTP200含accuracy字符串true/core_match字符串true，违反布尔协议，不转类型猜分。原37记录中valid_result仅36，保留完整state/输入/失败原包。40终态20model_error/11answered_with_gap/7answered/2timeout，14题记录ModelServiceError；后续须与普通预算墙钟区分，不能全算模型错。

新增recover_local_judge.py本机Ruff/compile过并提交push d1bd9cd9，局部部署新文件，SHA db06113b89950b267115699062dda08e297752597bdaae4ff601609a08b64502本机远端一致；未改活动retset/expand/API/119服务。新目录100 /var/tmp/sentrix-model-code-retest-expanded-20261129/local-q3/local-judge-recovery1复制原checkpoint，保存原输入/协议/state SHA与36完整有效分，score_saved原missing仅补4，QA0/原native_v2温0max2048关思考豆包Judge2，不放宽JSON。新PID2967356已Ssl，已launch禁止重放。

主聊新wake578c6fb8-ce96-47d3-bb43-5449d687b4b3在launch前注册；只观察新recovery terminal/failure及实际PID，旧04911回调已reconciled，原pair-recovery1失败保留。所有完整数据仍100，本机短状态。现home约3.62GiB（新checkpoint另占约0.44GB），不删迁其他实验。

完成接手：核36评分对象逐值不变，补4原包唯一请求SHA/responseID/usage，合原16+新40同56唯一题/定义SHA/答案fingerprint；云原16有效15合11分+1timeout、新40有效33合12分+7无答逐原因核对，服务异常 accepted null/普通墙钟计错。拆健康max_tokens1探测与真实QA，报告覆盖、质量上下界与共同无服务错误子集及Token视觉时延；不能把量化解释全部署差异。不动Flash封存/119模型/WeMM/其他任务、不自动1013。

## 2026-11-30 04:07｜规划修复两模型81终态验收，Plus小时额度阻塞

bd0edbe2回调completed，实际两组各81答评原始记录齐。服务器paired81-acceptance.json合新16+65核唯一UUID/定义SHA、evaluation_turn/answer_fingerprint、297部署源码SHA及相册0导入0embedding回执；四阶段Judge真实原包与汇总usage一致。所有已存QA原包请求SHA/响应ID唯一/关思考及新组temp0top_p1验证通过。完整答案/轨迹/raw及计算只100，本机仅paired81-summary与RESULTS.md。

豆包14/81→44/81（17.28%→54.32%），31改善49同1退化；规划阻断56→1，残余1题是source_text连续三次非题目原文，配对invalid_requirement0，未放宽条件。仍低于上周代码52/81；修复包含采样默认→temp0top_p1差异，不能全部严格归因代码。实际记录窗口新旧仍16384，131072配置全链覆盖问题未解决。

Plus本轮原始17/81，49题真实QA HTTP429，完整错误throttling/hour allocated quota exceeded（小时额度耗尽），不能当修复后最终能力分。正常无此错误共同32题修复前9分、后16分；其余49题在plus-service-review.json accepted_score=null，原始答案分保留，含1题原始得1分也标待核。未启动重跑/新Judge，不盲刷额度。全量配对含服务影响9升56同16降只作运行记录，不对外当模型退化。

豆包QA570→1441 HTTP全200、usage齐，3056179→8567067Token（+180.32%）；实际含图请求72→360，仅含图模型请求，不等于回看工具或题目覆盖。唯一工具trace397→1459尚未区分派发拒绝，不能直接称工具派发量。旧56题阻断少执行，故本轮恢复质量不证明降本；wall_clock_ms均值不是已独立验的入队交付时延。健康max_tokens1探测独立统计，空闲产品后台继续探测，计数为核验时点快照，不能当冻结QA成本。QA真实49×429与探测429严格区分。

短报告audit/model-code-retest-20261129/planner-fix/RESULTS.md，callback-bd0edbe2-reconciled已存。没有重启、放宽JSON、重跑已成功或扩1013；原Flash封存、119及本地40/wake04911cb6保持。后续优先修实际上下文解析、服务恢复后按49清单定向处理，保既有成功；未新启动业务任务。

## 2026-11-30 04:03｜三代码×两模型同81全部完成并合并核验

aeaf0df6回调完成，six×81=486有效分齐，先前64成功state/receipt逐SHA保留，本次新增422答卷。服务器matrix81-acceptance.json已核每题定义SHA、evaluation_turn/answer_fingerprint、292/294/334源码冻结SHA和共享Judge协议；新增380Judge真实HTTP请求SHA/响应ID唯一/usage全核，均200关思考温0max2048。没有发模型审计，Agent成本全量原包尚未本次验收。

原始成绩：上周豆包52/81=64.20%、Plus44/81=54.32%；本周原基线豆包46/81=56.79%、Plus49/81=60.49%；修复前bc豆包14/81=17.28%、Plus24/81=29.63%。上周到原基线豆包61同7升13降、Plus60同13升8降。bc规划阻断56/37题。上周Plus2题记录ModelServiceError，其余五组0；无该服务错共同79题上周44分、原49中47分、bc24中23分。原始得分保留，服务影响另列，不当修正最终能力分。

重要更正：六组真实记录窗口全部16384，配置131072未全链生效；旧首16报告128K表述已更正。不能拿本轮作为128K已验对照，须后续按客户端取值排查。两313K异常排除、诊断81不与历史1013约75%直接比。未重跑、重评分、重启或自动1013。

简短报告audit/model-code-retest-20261129/RESULTS-expanded81.md，摘要expanded/cloud/matrix81-summary.json，callback-aeaf0df6-reconciled已存。新规划修复712ce实验另在跑：豆包first16 12分+remaining65 32分=44/81原始54.32%（仅终态汇总读数，新组逐题验收待其独立回调）；Plus余65已启动，原wake bd0edbe2保持。home当前3.51GiB，仍高于阶段门槛2GiB。119本地追加40及恢复观察04911cb6独立保持，保护封存Flash。

## 2026-11-30｜旧本地扩测f288回调已核对，恢复评分完成

f288b665失败来自已知旧扩测controller的Inspect local child failure，关联云旧答评分父目录缺失；不是本地新故障。现场pair-recovery1/progress仍running，新观察04911cb6有效，本地40题worker46282 Ssl继续，无重派或重启。评分恢复53121已正常结束：追加40云旧答33有效分、归一分合12（有效均分36.36%），另7无答卷尚须核普通timeout等具体来源，未直接补0；这不是本地40题成绩，也不能当56最终对比。原failure保留，后续使用pair-recovery1真实阶段而非旧controller状态。已存callback-f288b665-reconciled.json。

## 2026-11-30 02:57｜本地首16验收与追加40评分恢复

535997c3回调已只读核完成，不重跑首16。服务器local-q3-cloudflash-retest-20261129/paired-first16-acceptance.json新存验收：16唯一UUID/定义SHA、原云答案SHA、当前292源码SHA与相册0导入0embedding回执一致；两组有效分逐evaluation_turn/answer_fingerprint核对。本地16有效9分、云15有效11分加1普通timeout计错，固定16原始QS56.25%/68.75%；12同分、本地1升3降。5题记录本地ModelServiceError（4端点连接超时、1结构输出502），其中1题仍得1分；无该错误的11题两边均8分，此为诊断子集，不能当修正最终模型分。

原包请求SHA与响应ID唯一校验：本地608实际QA HTTP=603×200/4传输错误无HTTP状态/1×502，已知19242229Token、5无usage，69含图请求；另2011 max_tokens1探测=609×200/1402无HTTP状态，已知8526Token，单列不能混成QA轮数。实际失败重试消耗保留，未知usage不填0。两组Judge15/14真实HTTP全200，Token20415/18069，与终态统计相符，关思考温0max2048同native_v2。只核保存请求SHA/解析响应ID，未重新构造原响应字节，不能声称response原始字节SHA独立复算；本地wall_clock字段也尚不等于已验入队到交付时延。

追加40原controller3475499已因云旧答评分缺父目录退出，46283亦退出；本地QA46282保持Ssl，不重派。新recover_local_pair.py本机Ruff/compile通过、提交push365310b8，局部新增helper远端SHA8d508599281989bf5c53a5611477b7e9641018768113f3fb4cceeebaf0d22074一致，不改原活动expand/retest/API。只恢复40份既有云答案评分，显式用豆包key，QA0；原缺目录错误及原日志保留。新scorePID53121已Ssl，protocol确认豆包native_v2，各2Judge。

新完整观察wake04911cb6-44af-485f-b3af-a9fd787462e3已在评分launch前注册，主聊/健康queue，直接只读同时观察本地40 QA与新云40评分，remote pair-recovery1/progress已回写。原f288旧controller失败回调不据此重启。后续先看100 /var/tmp/sentrix-model-code-retest-expanded-20261129/local-q3/pair-recovery1/{intent,launch,progress,terminal,*failure}.json及last-week两组terminal/scoring-state；已有launch只attach，完成合16+40核56定义SHA/答案评分来源、同题质量和服务异常。完整原包/答案/轨迹及计算只100，本机仅短摘要。原Flash封存/其他实验及119服务保持。

## 2026-11-30 02:53｜本地Q3首16完成，追加40已启动

本机local/terminal收到首16真实终态，远端local-q3-cloudflash-retest-20261129/terminal完成。16份均评分，原始QS9/16=56.25%；终态7 answered_with_gap/2 answered/5 model_error/1 planner_blocked/1 timeout，其中5题调用记录存在ModelServiceError，尚未逐题区分恢复成功与服务故障影响。云端既有同16旧答案统一豆包Judge得到15有效11分、1普通墙钟失败，固定16计错口径11/16=68.75%；不能把12.5个百分点差异直接归量化，须核5题服务影响与共同正常子集。

授权追加40已实际启动run code-model-last-week-strata-1795978410，worker46282存活，controller3475499存活，不重launch。local-q3/last-week/cloud-flash-reused/failure记录缺失judge目录FileNotFoundError，score-cloud46283亦尚存活（可能已成僵尸，不能据kill0判断工作正常），需读原日志修复独立评分阶段，不动本地在飞QA。原独立监控f288b665保持，不因该错误重答。完整数据仍只100。

同次只读核规划修复豆包余65已有44保存，累计60/81答、已评首16的75%；Plus仍首16已评68.75%、余65排队。修复根home余4.79GiB。当前只是进度查询，没有重启、改配置或新发模型审计。

## 2026-11-30 00:35｜修复版首16完成、扩大81中发现上下文限制不一致

现场只读核新实验：豆包first16与Plus first16各16完整评分，native_v2归一QS分别0.75（12/16）与0.6875（11/16），0缺分/0评分失败/0needs_review；两组Planner gate通过、0planner_blocked与0 ModelServiceError。豆包16的termination为9 answered_with_gap/6 answered/1 model_error；Plus为8 answered_with_gap/8 answered。不能以gate通过宣称所有答题配置均无缺陷。

控制器3865085与豆包remaining65 worker3973176实际存活，run code-model-planner-fixed-doubao-1795970033；00:34:47已保存0个新结果（仅开跑约1分钟，不能当未运行），Plus remaining65排队。模型共各81题计划，QA2/Judge2顺序执行，原wake bd0edbe2仍有效，无重复launch。

新发现：豆包首16的atm-10e3f876虽execution_status completed，终止model_error；真实调用记录12次PromptTooLongError，实际检查窗口16384（提示词约15.6K–31.9K），不是账户/连接错误。新8314 effective之前确认两个context配置131072，但18107/v1/models当前GET返回application_context_budget_tokens=16384；须继续追查实际客户端窗口解析与优先级，不能再称128K已全链生效，也不能把这题直接归模型能力差。当前仅只读诊断，未热改/重启在飞任务，未新发模型请求。首16成绩照原运行保留，配置差异需在正式对比中单列。home余6.0GiB。

## 2026-11-29 23:39｜规划条件契约修复并启动两模型复测（当前有效）

用户授权修复后复测。独立业务分支codex/planner-contract-fix-20261129从实际活动冻结bc736153建立，提交712ce2b9d3414b33d2b6b79d48fe9f27a6e71dc0已push；只替换intent/query_conditions/goal_planner三业务文件。Planner schema按条件类型约束对应角色，提示从同一角色定义生成，解析保留原严格判定并把具体字段错误反馈给重试；不静默改角色、不丢题设条件。231项相关回归、Ruff、三文件mypy通过；相对日期旧断言在bc原版也同样失败，未扩大修改。

服务器独立根/home/realmagic/xy/benchmarks/atm-bench/experiments/planner-contract-retest-20261129，完整release其余py与bc冻结manifest逐SHA相同。单独相册SQLite副本/独立向量索引，复用原媒体与向量，0新建库/embedding。独立8314按阶段顺序供两模型使用，原8310/8311/8313、119及旧Flash四全量不变。业务712ce2b9，helper提交513a0630/SHA b11463a23898e4754d635107a5ec251723cbf13f4ec27b3d19f56bd56be67eff已同步。

离线重放0模型调用：81份旧Flash合法规划全保留，170份原实际invalid_requirement拒绝输出仍严格拒绝并带具体解释；豆包与Plus真实新schema预检各1次HTTP200且规划通过。初次离线helper筛选与原归一顺序不一致已修并提交，原失败另存offline-initial-helper-failure.json，当前failure不存在，不据此重放QA。

控制器3865085实际存活，豆包first16已启动run code-model-planner-fixed-doubao-1795966749；effective已核代码712ce2b9、131072上下文、workers2、100模型/600工具。Plus尚排队。顺序为豆包16→Plus16→豆包65→Plus65，每阶段QA2后同豆包native_v2 Judge2。首16须16保存、每题Planner通过、0planner_blocked及0ModelServiceError才扩大81；剔除两313K异常，不自动1013。新QA统一temperature0/top_p1/关思考，原豆包默认采样与此不同，比较须写明配置差异，不能把全部变化归代码。

主聊完成/异常回调bd0edbe2-91fb-46e3-89e6-b54e2f6a3604已在launch前注册，doctor健康queue；本机audit/model-code-retest-20261129/planner-fix/monitor/latest已实际收到run短状态，非仅注册。根controller-launch与各阶段launch已存在，不得重prepare/clone/launch。失败按实际QA/Judge/gate阶段仅续缺项，保成功及原包；所有答案轨迹HTTP原包和逐题计算留100，本机仅短摘要。home余6.38GiB，每阶段前2GiB空间门槛。

后续回调：先读本机monitor/latest/terminal/observer-error及服务器根failure/terminal/controller.log、各planner-fixed/{doubao-first16,plus-first16,doubao-remaining65,plus-remaining65}的started/effective/qa-terminal/terminal/gate/failure；比较同题旧新分数、规划阻断、条件保留、真实HTTP/Token/工具/视觉/时延。新旧答案和分独立保存。普通预算/模型墙钟超时计错；服务异常及待评分保null。未完成前不得称提升。维护两AGENTS/T006。

## 2026-11-29｜Flash与豆包同题规划对照已确认接口缺陷


对照81题的已存Flash规划轨迹和本次豆包197份规划HTTP；两产品8303/8313实际加载同一release-bc736153路径，intent/query_conditions/goal_planner/chat_client四文件与扩测冻结SHA一致。81题首轮系统提示逐字相同。本次豆包197请求的response_format均与冻结代码生成结果相同。

Flash81题均获得有效规划，共82个已有规划输出；离线重放81次通过、1次condition_source_not_in_question，重试后通过，0次invalid_requirement。豆包被阻断的56题，Flash同题56题全部有通过的规划。Flash事件条件共82次使用event/anchor；豆包会输出event/event等组合。豆包197份输出内共289个非法配对仍分别属于请求schema的dimension和role枚举，说明请求schema缺少配对限制。

确定性离线例子：保留同一需求其他字段，条件dimension=event/role=event时返回invalid_requirement；只把role改anchor即通过。没有模型调用，也没有把修改后的规划或分数写回实验。该结果证明接口定义与后端校验不一致，可稳定复现。

抽查3份已存Flash规划HTTP：系统提示和完整response_format均与同题豆包一致（其中2份HTTP200、1份旧HTTP400，仅用来核请求定义，不能称3份全成功）。网关cloud_gateway.py保留response_format，仅移除chat_template_kwargs并转换thinking参数；未发现对豆包另走一套规划校验。

还存在采样设置差异：上述Flash请求temperature=0，豆包全部197规划请求未显式传temperature/top_p，max_tokens=2048且finish_reason均stop。豆包最终使用供应商默认采样值，当前未核该默认值，不能称两模型采样完全一致；也不能据此量化温度对56题阻断的贡献。

结论：存在规划接口代码缺陷，具体为schema未约束类型角色配对、提示未说明完整配对、重试吞掉具体校验错误。Flash本批输出稳定符合后端配对，掩盖了缺陷；豆包输出习惯暴露了缺陷。无需新增QA即可证实代码问题，但修复后质量需同题验证。修复应统一schema/提示/解析规则，回传具体字段与允许角色，并明确统一采样参数；不应笼统放宽校验或删除题设条件。本轮仅离线诊断，活动业务未修改，未重答/重评。

服务器完整对照：同目录planner-contract-comparison.json、planner-wire-sample.json。
helper提交9f741061，SHA256 82ee40041c7ccb2e9ccaacc3105608b19751fae66bd59274f849f7472c4284cb；Ruff/compile通过，本机提交后同步SHA一致。


## 2026-11-29｜改进版豆包低分规划阻断核查


2026-11-29；冻结业务bc73615327e62f5dcd60ae018a61aae883759ad8。只读已存结果、评分、168份HTTP原包，用实际部署校验器离线重放；新增模型请求0。

81题归一化得分合14分，主分14/81=17.2839506%。56题终止原因为planner_blocked，三次规划都未通过，共168次，HTTP均200且JSON全部合法。这56题评分合1分；其余25题合13分（52%）。不能用其余25题均分推算修复后全81题成绩。

167次invalid_requirement全部来自conditions校验的类型与角色搭配错误，并非缺predicate或JSON损坏：

| 首个被拒条件 | 请求次数 | 实际允许角色 |
|---|---:|---|
| dimension=event, role=event | 156 | anchor |
| dimension=event, role=mentioned | 2 | anchor |
| dimension=event, role=venue | 6 | anchor |
| dimension=source, role=document | 3 | asset |

另1次condition_source_not_in_question：条件source_text未逐字保留用户问题的连续原文。上表按每份规划响应首个失败条件统计，不代表响应内仅一个错误；次数不是题数。

实际部署condition_schema给dimension和role分别列枚举，role为所有类型的并集，没有表达类型与角色的配对约束；parse_conditions另按ROLES检查配对。规划提示词未完整列出这些配对，event只接受anchor未明确说明。异常在parse_declaration被合并为invalid_requirement，重试反馈仅要求字段齐全、合法value_type、布尔required、conditions数组，未返回实际invalid_condition_role及允许角色。56题各三次失败，记录支持该反馈未能帮助恢复。

结论：本次低分大部分由规划输出与校验规则衔接问题拖低，56/81题（69.14%）在检索答题前即被阻断。该成绩代表冻结bc版与豆包的整条链路实测，不能直接解读为豆包检索答题能力只有17.28%，也不能据此判断改进思路无效。其余25题仍只有13分，修复后效果须另验。本轮未修改活动业务、重答或重评。

服务器完整诊断：/var/tmp/sentrix-model-code-retest-expanded-20261129/this-week-improved/doubao/planner-diagnosis.json
离线helper提交6cbd1bf7；本机/服务器SHA256 fe7d4d6ec82c5019cc171d308bc65a6450eb9f60ecf847e31efe360643deafd9。
实际intent.py SHA256 f1569f19a6d4bd2affeccbe0cc6647e891c605672f84ad1ddf348f2084a0f5a8。完整题目、答案、轨迹及原包均留100，本机仅本摘要。


## 2026-11-29 22:42｜扩测进度与改进版豆包规划校验阻断

云豆包上周55/81（新增39、16旧分），本周原48/81（新增32、16旧分）仍答题；改进bc已81答/81有效分=14/81=17.28395%。三Plus扩测仍排队，旧上周/原各16答分保留，改进Plus尚0，不报启动。改进版56/81题终态planner_blocked，逐模型记录为168次planner HTTP200/complete，167次output_format_error=invalid_requirement、1次condition_source_not_in_question；属规划输出被当前业务校验拒绝，不能归为账户故障或据此声称质量改进。执行completed与答题正确不同，原结果/源码冻结，本次只读取证，不擅自改业务或重答。两旧组还有大量本地PromptTooLongError，与实际HTTP分开。

本地Q3已9/16保存、尚未评分，controller3196403/QA3197537仍活；40扩测等待首16终态。记录3次ModelServiceError（agent2/planner1，其中明确1次HTTP502），须继续按完整原包区分服务故障，不能都记普通模型错。本次未重跑或重启。根分区余6.3GiB、home9.0GiB；本扩测/var/tmp根约3.8GiB，其他大目录也在同分区，未删迁其他任务。后续继续核磁盘，避免写满；现有云aeaf0df6/本地f288b665/原16的535997c3监控保持。短摘要audit/model-code-retest-20261129/expanded/status-20261129-2242.json，完整证据只100。

## 2026-11-29｜按用户授权扩大样本，并加入本周改进版豆包和Plus

当前有效范围从首16扩为三代码×两模型各81（原83减用户明确不重跑的两313K异常题），本地独立配对扩56。先16验收的旧停止点已被本次扩大授权取代，仍不自动1013。上周ffec+bounded/本周原30c/本周改进bc736153实际部署路径及source SHA已核；改进版明确取8303实际bc发布目录，不将本机未部署a067计入。上周及30c的四组首16共64份评分按旧scoring-state/acceptance SHA保留，只新增422QA，旧成功不重答不重评。

100扩测根 /var/tmp/sentrix-model-code-retest-expanded-20261129；原home约9.4GiB，根分区原23.7GiB。旧两代码data直接链接既有复测副本，改进版另复制冻结SQLite、共享媒体、使用保存向量建索引，0新import/embedding；其他原库cache不动。新准备及intent/每组missing快照均已落盘，禁止重放prepare/clone。云controller3475495，三组豆包run尾1795954830已真实启动：上周65缺题、本周原65缺题、改进81题；各2QA，实际8310/8311/8313、128K/100600配置已核。首批17HTTP全200/关思考，11个非max_tokens1诊断探测。各组答完后豆包同native_v2/温0max2048/noGT Judge2，三组豆包完成后再启动Plus三组，不把queued称已运行。QA采样沿用服务默认，未写温0。

本地扩测controller3475499仅排队等待原local-q3-cloudflash-retest-20261129/terminal.json，原controller3196403/QA3197537保持，不重启在飞。配对源为representative83-missing-qa-20261127-v7/large明确128K的59题，按原序排3题明确服务故障，保留普通模型预算/上下文/墙钟失败，选择不看得分。56题中原16全部复用，只增40；原16完成并空闲后复用8312/同data，上周代码/单槽/128K100600/HTTP1800/题级3660。云端旧答同豆包Judge追加复评分，不发新云Flash。须按56的定义SHA和答案版本配对，六组81另报交集，不能混用题单。权重/采样/后端差异仍须随本地结论说明。

helper81978a59及watcher f1712f05本机Ruff/compile、原生thinking捕获测试通过，subset检查顺序/定义不变/源不变/重复或未知ID拒绝通过。仅同步新根expand.py SHA fbc01b01d3b3b9a073908d6eb893d0eef30944f41ed3a31db38ed05ab0c19fce和retest.py SHA b21afa83c8923177c194b5dac5a972a46ebbf3fba6d4b7c59eacdc8462335b8d，远端一致；原在跑local_q3.py及旧retets文件未热更，Agent业务源码不改。

主聊新wake云aeaf0df6-5be9-46db-97c8-887e3ae9fd34、本地f288b665-c870-4188-9eb5-861b49468e14已注册且latest已回读，独立监控7天；原535997c3首16监控保留。仅取短状态到audit/model-code-retest-20261129/expanded/{cloud,local}，完整证据只100。失败先分controller/QA/Judge及真实在飞，成功保留，仅missing续，不放宽解析。原四Flash仍封存。完成核81唯一题与新旧指纹合并、同题质量变化、Token/工具/回看图/时延，普通模型超时计错、服务异常null。简短计划为expanded/PLAN.md。

## 2026-11-29｜云端四组首16复测完成，同题得分与证据已核

四组固定同16题、同Flash冻结相册、128K、100模型/600工具预算、各2QA；统一豆包native_v2/温0max2048/关思考Judge2。全部64题均有答卷及有效分，无无答卷项。上周代码/本周原30c：豆包2.1 Lite为14/16=87.5%和12/16=75%；Qwen3.7 Plus为10/16=62.5%和14/16=87.5%。从上周换到本周原代码，豆包12题同分、1改善3退化；Plus12同分、4改善0退化。方向相反，当前16题不支持本周代码普遍退化，也不能认定代码等效；这次只完成首16验收，历史全1013约75%尚不能据此视为复现。

四组acceptance已逐答案fingerprint/定义SHA/评分协议SHA核齐。64次Judge原请求全部200/usage完整，总73027Token。Agent边界四组HTTP315/340/366/278，包含78/93/72/74次max_tokens1探测，不能当真实决策轮次；本周豆包唯一无HTTP状态的ReadTimeout属于诊断探测，其他1298条200。QA沿用服务默认采样，未显式temperature；不写QA温0。源码文件SHA与相册准备回执均通过，0新import/embedding。逐题完整matrix-acceptance.json及原包只在100/model-code-retest-20261129；本机仅RESULTS-first16.md与callback短回执。

汇总helper summarize_matrix.py已本机Ruff/compile验证并提交push f25ad75c；仅同步该文件到100，SHA 0d45c04d4a6b68449302d05e69bb70f4ad64d64d667e79d06ad0e09842904b17一致。计算只读已存证据，0新模型请求。49da7cf8回调reconciled，不重启已结束控制器，不重复QA/Judge。旧37fb预检QA0失败保留。

119 Q3 controller3196403/QA3197537仍运行，独立8312/上周代码/单槽首16，未出qa-terminal；有效完成/异常wake535997c3-4558-4e1a-8047-53e911bd1dd6保持。其题单与云四组交10题，应同另存云Flash16题配对，不能混表；云旧答15有效11分、1普通墙钟计错，固定16主分68.75%。本地模型为GSQ-RCO/IQ3_XXS，与云权重未证一致，结果不能全部归因量化。原四Flash全量仍SIGSTOP封存，首批云任务停止，不自动83或1013。100/home当前约9.6GiB可用；完整证据留服务器。

## 2026-11-29｜旧云端监控回调已核，本周原代码豆包首16为75%

37fb840a旧控制器回调失败，原因仍是上周组首启reasoning_max_steps校验QA0，并非恢复任务失败。原控制器等本周原代码子任务结束后才返回旧失败，未启动Plus。恢复控制器3189129及独立监控49da7cf8保持，禁止重放旧controller/prepare/launch。上周恢复组已完成16题QA、进入评分；本周原30c豆包16题答题评分全齐QS75%=12/16，当前无预算/墙钟无答项。12份answered_with_gap与4份answered是Agent终态，与12分不是同一概念。

完成组acceptance.json已在100/model-code-retest-20261129/this-week-original/doubao保存。294源码SHA、固定16唯一UUID/题定义SHA及相册准备回执通过，0新embedding/import。16Judge HTTP全200、原温0max2048/关思考/无图输入，16唯一响应、20912Token与评分汇总相符。Agent边界捕获340请求含93个max_tokens=1诊断探测；339 HTTP200、1无HTTP状态且无usage，已知1478082Token、27含图请求。这是传输层总量，不能把340全叫Agent决策轮次，也不能说Agent原包全200；具体失败类别后续分项。审计只读原包、不发模型。helper a0cca81d本机Ruff/compile、提交push后同步，SHA e828dd6b2f6526c9632a35859e4c34562d450a2ee150081e4f5708db127d7aea匹配。

该75%仅本轮固定诊断16题，不据此认定历史1013约75%已复现。须待上周同16评分完成再同题配对；Plus尚未启动、由有效恢复控制器接续。本地Q3原run code-model-last-week-strata-1795945628仍运行，535997c3有效；旧Flash四全量封存保持。完整证据仍只100，本机仅短回执；不因本次迟到通知重启或重评。


## 2026-11-29｜Strata三项预检通过，首16配对复测已启动

119 Strata PID963806保持，真实入口192.168.1.119:8081，131072上下文/单槽。文本与原生工具调用通过；本轮实际发送224×224左右红蓝色卡，正确返回左右颜色，HTTP200、90Token、2.89秒，关思考。完整请求/响应只留100/model-code-retest-20261129/local-vision-probe；权重头确认为Qwen3.8-Flash-Next GSQ-RCO、qwen4exp，GGUF v3/IQ3_XXS两分片，不能据文件名断言与云端权重相同。原WeMM/embedding保留。aa6f03ae回调已核，本地基础预检完成不等于QA完成。

云端上周豆包首启在派题前因旧版未提供reasoning_max_steps诊断字段被拦截，QA0；100模型/600工具实际正确。55c987f4修实验配置接线，原失败记录保留，未改Agent业务。恢复控制器PID3189129，last-week/doubao-recovery1新run code-model-last-week-doubao-1795945361，各2QA；本周原30c的豆包原run code-model-this-week-original-doubao-1795944932未重启。豆包两组答题评分结束后才启动Plus两组；不重放原prepare/controller。新只读wake49da7cf8-c159-4479-808f-6aedb16d3df2，audit/model-code-retest-20261129/cloud-recovery1；旧37fb可能对原控制器失败通知，不能误认恢复答题失败。

本地配对根100/local-q3-cloudflash-retest-20261129，37a0d251源码本机验证提交push后逐SHA同步。上周代码独立8312、相同Flash冻结相册、128K/100600、1QA；单次HTTP和聊天等待1800秒、题级3660秒。controller3196403/QA3197537，run code-model-last-week-strata-1795945628；已核diagnostics真实119端点/模型/1worker/预算，首条模型HTTP200有usage。冻结相册副本及既有向量索引准备通过，0新import/embedding，媒体共享；home约10–11GiB。

题单从representative83-missing-qa-20261127-v7/large的59题明确128K版本按冻结原顺序选16，仅排原调用明确接口故障，普通预算/上下文/墙钟失败保留，选题不读得分。selection.json保存定义SHA、原答案SHA、原run、配置、排除证据及与云豆包/Plus首16交集；两首16不能默认相同。旧Flash答案单独保存cloud-flash-selected.json，不发Flash。豆包同native_v2/温0max2048/noGT图片元数据/Judge2复评已完成15份有效答卷，另1份执行超时按用户口径计错；新本地答案同Judge2后才做逐题质量配对，原Flash分保留。目前不发布模型优劣结论。

QA参数抽查：原上周云Flash传输层与本轮传输层均不强写temperature，当前新QA原请求未显式该字段，不得声称QA温度0。Strata安装源码server_parts/http_api.py对qwen4exp关思考默认0.7/top_p0.8/top_k20/presence_penalty1.5，云端默认待核；只作部署整体对比，不能纯归量化。Judge原协议明确温0另计。

本地完成/异常wake535997c3-4558-4e1a-8047-53e911bd1dd6，audit/model-code-retest-20261129/local。已有controller-launch/intent/prepared禁止重放；回调核worker/score-cloud/failure及实际进程，成功保留、仅续缺阶段。所有完整轨迹、答卷、原包与统计只100；本机仅短状态。四旧Flash全量仍封存，16后验收，不自动83/全量。


## 2026-11-28｜27补跑余2再次受账户故障影响

2fa1d928终态已核：missing2-recovery1两份答案均含Access denied/overdue-payment账户错误，两个Judge均HTTP400 Arrearage、分数null。execution_status completed只表示采集到输出，不作为正常成功。18有效11.3333333分与7正常墙钟超时保留，余2仍属服务异常待恢复，不计模型错、不发布27 accepted overrides。完整证据服务器保留；本次未重发QA/Judge。账户恢复后仅定向续2，先核旧turn/新attempt避免重复，与四全量暂停现场一起恢复；不继续盲试。

## 2026-11-28｜云端再现Arrearage，四全量停止新派题（当前有效）

02:04左右四Judge均needs_review，上周大与改进大原评分state已核HTTP400/Arrearage/overdue-payment，完整错误留服务器；非磁盘或模型答错。四QA3029275/76/77/78已SIGSTOP，仅暂停派题和轮询，产品在飞自然继续，未取消/重启/重发。暂停核实Tsl；答卷保存数上周大647、改进大457、改进有限485、原Planner大819；有效评分525/404/454/770。进程存活不等于调度运行，旧watch显示qa_status running及dispatch_paused false为最后快照，实际SIGSTOP优先。home23GiB。

凭据恢复前不盲重试Judge或续派；需账户恢复后核一次真实请求，再先GET收回在飞已完成turn与逐UUID服务故障分类，复用成功评分，只补missing。pause_account_outage.py a3b28f7d本机检查/提交→100 SHA406e9ddd通过，远端full-disk-recovery-20261127/account-outage-pause-20261128.json保留证据和4PID。b977回调已核为真实评分账户故障，监控已退出；原2fa1d928两题补跑监控独立保留，不重挂任务。之前全量6–20小时预测不含此次账户等待，应从恢复后重估。用户停止的上周有限仍停。

## 2026-11-28｜上周大预算27服务故障补跑：25题确定，仅续2题

265d2回调已核：preserved18与missing9均终态，合18有效分11.3333333、7正常3660秒无答卷计错；另2条POST outcome unknown after ReadTimeout属提交异常，不能计模型错。逐产品DB核两qa_id无恢复1启动之后的新turn，独立missing2-recovery1仅续这2题。原missing2诊断10秒超时QA0；recovery1初缺模块QA0，仅worker改用已提交延长诊断helper接续。实际PID3247518/run missing2-recovery1-1795801489，QA2后Judge2，预算100/600及128K/相册原代码保持。完整证据留100。

新wake2fa1d928-74a8-4c3e-98e7-a978c3ecfe48，audit/baseline-account27-missing2-monitor-r2；b892旧观察器仅脚本路径缺失，不能当QA失败。finalize_account27.py尚未通过完整27核验，未发布accepted overrides、尚未接主汇总。待合preserved18+missing9排除两未知+新2版本；核定义SHA/答案/评分及唯一raw。已验旧18的11JudgeHTTP，missing9的6HTTP尚待继续核；禁止重答已确定25题。四全量b977保持，当前home23GiB。代码4f9b8292/db208e65，本机Ruff/compile通过；只同步运维helper、不改产品或重启服务。

## 2026-11-27｜三版部署与已有同题核查完成

上周292 Python=289ffec+3个9363d4b预期文件；原基线294/294匹配30c67e74；当前两组改进297/297匹配bc736153。实际源码上周→原46文件不同、原→bc25不同，a067未部署。三版都有Planner；4aa主要实验接线非新增Planner。128K且排除账户故障的共同有效83子集：上周→原有限58同44/升5/降9，大56同42/升6/降8；上周→bc有限58同43/升11/降4，大52同38/升13/降1。全量混合配置有效交集有限411同292/升57/降62，大328同231/升44/降53。只能说两原基线整体得分接近，不能认定等效；bc与上周有实际同题差异，保留当前全量。只读取证0新QA/Judge、不改任务。明细留100 existing-version-comparison-20261127，概要本机候选audit/existing-version-comparison-20261127/核查结论.md；指标报告“上周无规划器/本周加上”已更正。

## 2026-11-27｜Planner版本关系与实验命名更正（当前有效）

上周豆包、本周最初Flash及30c双预算原基线均已有Planner；没有新增Planner实验。“带Planner版／基于规划器改进版”不能作为区别两版的名称。30c是本周双预算原基线，bc736153才是后续查询条件融合改进版。已有30c有限1013结果直接复用，不为Planner重复测；旧代码＋Flash若继续，目的是代码／相册对照，不能推断两组效果相同。具体版本、证据和复用规则见[统一版本说明](/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261126-flash-dual-baseline-plan/版本关系与结果复用说明.md)。

本段仅更正解释，既有run、评分、全量续跑和wake记录保持；四组中improved名称须结合实际业务SHA识别，不从名称推定Planner差异。本机a06705cb尚未部署，不能归入活动bc版效果。取证／评分／大文件留.100，本机仅短状态。


## 2026-11-27｜两版四组全量按缺题继续

用户授权上周基线与本周基于规划器改进版继续全量；覆盖各20/30有限与100/600大预算四组。原四run仍dispatch暂停，产品在飞零后启独立missing-only快照，避免原pending队列重答代表补测。复用原始全部已处理及有限55/大59补测、融合24账户故障重跑，原始答案轨迹评分均保留。上周有限继承424/待589、大继承368/待645；本周有限继承83/待930、大继承84/待929；合并目标各1013。

远端根`/home/realmagic/xy/benchmarks/atm-bench/experiments/full-four-continue-20261127/prepared`，四QA PID2131198/2131199/2131200/2131201，run后缀baseline-limited/large及improved-limited/large-1795766748。并发16/16/8/16，保持产品原上限；预算/128K/关思考/Flash自相册/冻结业务代码不变，未重建库cache。Judge独立PID2131203/2131202/2131208/2131207，各2并发云端直连native_v2原prompt/noGT温0max2048；原完整成功对象在各judge/preserved-scores.json，计372/285/83/78，缺分与新答案持续评分。融合先补原第84题已新增1有效。完整证据仅留100，本机仅短状态。

运维脚本continue_four.py/test_continue_four.py、watch_four.py已本机2测试/Ruff/compile、commit98e0c9d9/540439e4/f2eead63/75cea7d9后同步；continue SHA61772ccea1963cbc81aabe27b54470ea36f53eaab75abdf71923dcb8c3e59f57，watch SHA7efa8cf3b9d0bb9671f0c757fd699d8266bcfb6b881f20454b9a3e16b8ec174e。wake ec1fb60a-5a2f-4757-9792-5ce0ab5bde0c已登记主聊01a20d13-6178-7312-b64e-a50c8a233ca5，listener healthy/queue非dry-run。简短状态本机audit/20261126-flash-agent-candidates/full-four-continuation-20261127/latest.json；失败先查对应failure/qa-terminal/judge/terminal及原包，禁止重放prepare/launch或成功QA/评分。全量完须按manifest选定答案版本与score fingerprint核合并1013，再报质量成本需求指标；约313K异常不重跑。002/005未结项。

## 2026-11-27｜有限Judge恢复2与128K切换已启动排空

有限Judge原恢复1在69有效分后，atm-e388993e-fac9-44a2-a83d-d6ee44be5ee8为execution_status=timeout且无answer，旧采集器误GET answer导致404。固定revision c99b92444bd345f48117d995669bb770真实GET确认；不是Flash评分请求失败。复用已验证2ecfb13f follow/helper，旧69完整成功对象/全部state文件SHA合并保持，仅启动recovery2-limited用户单元，不动large。初验73已处理、72有效QS40.2778%、1无答卷超时、可评分缺分0，评分继续各2并发/关思考/温0max2048/native_v2/noGT/HTTPS直连。新增3分原包审计待后续增量验收；旧成功不重评。新观察wait a5e1a2b5-02c6-4c2e-889a-095b6d846c9b；e2e1b9e6已reconciled。

最新128K授权已开始实施：本机新增switch_context.py，4回归/Ruff/compile通过后提交0858a3e9，远端SHA/compile及334产品源文件保持核验通过。新单元sentrix-flash-own-memory-context128k-switch-1并行处理两组：control先pause_after_completed=1停止新派题，16QA配置不改；等评测executed=completed且DB pending/running=0连续两次，再仅重启对应api，将两context参数改131072并核diagnostics，保持eval PID及所有其余运行配置，最后恢复1013派发。当前处于排空阶段，不能声称128K已生效；不取消在飞、不动Judge/原run/相册DB/cache。约313K异常已按用户要求排除重跑、直接记上下文错误，保留旧分。

128K切换观察wait 4eaa4d8a-6362-4103-b409-20955cf8f30a，终态先核各group/effective/terminal，失败仅接实际缺阶段，禁止重放脚本。原QA观察9f6a3f64及large评分aa97806e保持。最终16K超限失败的其他题重跑仍待逐题确认及调度，需保留旧版本、新答案独立Flash评分；重测API要求原任务空闲，不能绕过活跃任务限制或覆盖旧分。证据候选audit/doubao-code-flash-memory-direct/full-1013/{context-128k,judge/recovery-2-limited}及远端context128k-switch-1；002/005未结项，原baseline/conditionfusion/119high/raw/Oracle保持。


## 2026-11-27｜128K重跑范围更新：超大上下文异常直接记错

用户最新明确要求：已确认约31.3万Token、仍超过128K的异常题不再重跑，记录上下文超限错误。首16取证对应两组各2题：atm-230bf920-cc9f-46c9-a77a-f0ce976e5bb7（2022年3月访问地点）、atm-8f1df1d0-aae9-447d-a18d-b12ad401d7d5（Porto第三天午餐）。保留原答案/轨迹/评分，错误分类独立记录，不覆盖历史裁判分。后续同类超128K异常沿用此规则；其余最终因16K超限失败的题才进入128K重跑和新答案评分，曾超限但最终成功不重复派题。

两组128K实际运行切换尚待实施；已确认旧产品从启动配置构建client，无运行时settings更新接口，正在核最小停派/排空/产品重启方案，保持在飞答案和原相册/DB/cache。证据：候选audit/doubao-code-flash-memory-direct/full-1013/context-128k/retry-policy.json。各16QA、各2Flash Judge、关思考直连及20/30和100/600预算保持。


## 2026-11-27｜原limited1013质量与完整成本证据验收

1013固定版本轨迹/文件SHA和12950唯一HTTP原包及完整payload已验：12949×200、1视觉400后重试；12237主+713视觉HTTP，712成功视觉观测，713图像载荷非空并存SHA。全请求关思考/温0/max4096以内、成功响应无reasoning且usage与元数据一致，已知Token162458019（视觉613368，成功usage不重复计）；400无usage单列，不能报全200或总成本绝对齐。平均324.798秒、中位214.410秒；限额模型370题/36.5252%，工具14题/1.3820%，645本地超长不计HTTP；工具12934准入101拒绝共13035trace。逐题budget.model_attempts=实际HTTP成立。

最初c02c1b53核验只剩2调用不匹配：用已执行工具反推模型完整response IDs遗漏各1个未执行调用。固定评分revision GET两条debug response取齐完整IDs后分12948+2核验全部通过，原失败清单/日志保留；不放宽匹配、不改Agent/评分。完整payload只读helper845a376d本机3回归/Ruff/compile通过、先commit后隔离同步SHA/远端compile/真实12950验收。callback-c02c1b53-reconciled已存，迟到只读。

原QS43.659568%/1013有效零缺分、旧771保持、新242补评不变，265complete/714partial/31failed/3blocked；0QA重答、0成功分重评、0审计模型请求，原有限自然终态不重启，其他服务/原large与全量保持。证据双基线audit/limited-full-final-review/{RESULTS.md,acceptance,agent-metrics-summary,agent-http-merged-verification,agent-payload-verification,http-recovery-1/failure-diagnosis}。本组验收是基线证据，002/005仍未结项；不将不同覆盖均分或两个预算同时变化归因Planner/单因素。


## 2026-11-27｜原有限1013轨迹完整，预算与时延统计已齐

恢复1 c6f5a278已采齐1013唯一qa_id，全部评分revision一致、逐receipt文件SHA通过，83旧证据复用；callback-c6f5a278-reconciled已存。预算stop_code：model_call_limit370题/36.5252%，tool_call_limit14题/1.3820%，629无；平均324.798秒、中位214.410秒。模型HTTP12950=12237主调用+713视觉HTTP，645本地超长不计HTTP；工具准入12934/拒绝101共13035轨迹。712视觉观测中有一次400后200重试，两次HTTP分别计，逐题budget.model_attempts与实际HTTP总数完全相符。记录Token162458019，原包成本核验尚待完成。

已用已验helper SHA20951395准备全12950原包唯一匹配，读共享历史raw无新模型请求；wakec02c1b53-a1d7-4550-a392-9a9d3ea3059a。完整问题/调用类型/usage-cache/响应toolID/视觉问题/时间窗核对，需核400无usage与712成功视觉非空图片，不能预报全200。证据双基线audit/limited-full-final-review/{trace-integrity,agent-metrics-summary,agent-metrics-items,agent-http-exact-config,agent-http-launch-registration}。原评分1013齐QS43.659568%保持，其他任务不动，002005未结项。


## 2026-11-27｜原limited1013轨迹采集按评分旧版本恢复

0fe9888f只读采集在有序进度83时遇版本保护：终态当前详情revision 33d5274f与当时评分导出d3dc7357不同，原脚本误直接比较；不是答卷丢失。84完整receipt逐文件SHA保留，初始失败终态/旧item.json均保留。两个失败题用评分保存的trace_storage.item_index和旧revision真实GET qa_id及全content/trace通过。新collect-pinned-recovery1只读采用评分原始索引/版本，另存pinned-item.json，不覆盖旧取证；新预检2题完整通过，成功receipt复用，缺阶段续采。

恢复1 wakec6f5a278-e120-48a9-a9c8-e95e7899e113已注册当前主聊，listener healthy/queue/非dry-run；目录双基线audit/limited-full-final-review/trace-recovery-1。旧callback-0fe9888f-reconciled已存。QA/Judge请求0，1013有效评分及QS43.659568%不变；后续汇总预算和真实HTTP/Token/时延仍待采齐。原所有活动实验/服务/相册raw/评分保持，无远端业务修改。


## 2026-11-27｜原有限预算全1013结束且Flash评分全齐

北京时间01:55观察原run ea4413终态completed_with_errors；业务30c67e74、20模型/30工具、4QA保持，1013唯一UUID已逐11页GET核齐。执行状态265 complete/714 partial/31 failed/3 blocked，终止原因370 step_budget_exhausted、31 model_error、265 answered、344 answered_with_gap、3 guard_blocked。处理完不等于全部答题成功。

持续Flash评分已追平1013/1013，0缺分，QS43.659568%（总分442.2714285714/1013，含列表部分分）。旧771完整结果与三源state SHA保持，新242份输入固定revision/answer_fingerprint/diagnostic全核；204真实JudgeHTTP按responseID及完整canonical请求响应SHA/usage/time唯一匹配共享raw，全200/关思考/温0max2048/native_v2原prompt/noGT，187259Token；另38程序分。0重答、0重评成功、0审计模型请求，原run评分字段未写回。callback-a38f0e0a-reconciled已存，迟到只读。

全1013 Agent预算/HTTP/Token/时延尚待审计，列表投影12882模型/13035工具不能当真实HTTP成本。已新登记GET固定qa_id/revision全content+trace采集wake0fe9888f-79b5-4c24-8bd3-1a0cd9313bbb，复用同revision已完整83及逐文件SHA收据，只采缺失；单题新GET预检通过，4只读取证并发，禁止重放QA/评分/prepare/复制库缓存。后续看trace-collection-terminal及逐receipt，只续缺阶段，完成再汇总预算并唯一核新HTTP、视觉Token去重。

证据：产品audit/20261126-flash-dual-baseline-launch/limited-full-final-review/{RESULTS.md,acceptance,score-summary,run-status-summary,scored-answers-1013,local-integrity,judge-http-exact-verification,trace-collection-intent,trace-launch-registration}.json（RESULTS为md）及callback-a38f0e0a-reconciled.json。原large 7a6f8cfa、持续Judge344c03b8仍活跃，有限线程自然完成不重启整个评分器；其他旧代码双全/条件融合/119high保持。约51GiB空闲，无本轮迁移删除。002/005未结项。


## 2026-11-27｜全量Judge大组无答卷404已修，按组独立接续

01:22恢复1大组采集两题失败：qa95891f4f/f05d1f2b的execution_status=timeout，3660秒未取得答卷，详情无answer/runtime_turns；旧采集器仍GET answer内容得到404。原39有效评分未变，失败批次Judge0；有限原线程与两组QA继续。修复2ecfb13f在固定revision读取qa_id、确认执行失败且无答卷后记录unscorable，跳过Judge和均分分母，继续其他答卷；不把Agent failed/无答卷补0，不重答QA。完整正文存在但执行失败仍留人工检查，未放宽评分协议。

本机7回归/Ruff/compile→commit→隔离同步follow/helper双SHA、远端compile与172源码manifest/真实2超时+1完整答卷GET验收→push。recover_follow_group合并旧16及14批状态完整成功对象，核原scores及全部文件SHA一致；只新启大组BASE/full-1013-judge-recovery-2-large，单元sentrix-flash-own-memory-full-judge-20261127-recovery2-large.service/PID415332。原有限恢复1单元/PID285298继续，未动Agent产品334源码/两组16QA/20-30及100-600预算/原run/库cache。

01:29核有限处理50、有效评分50、QS38%；大处理43、有效41、QS53.6585%，2执行超时无答卷、可评分缺分0。新增2JudgeHTTP完整request/responseJSON/responseID/usage/time唯一raw匹配全200、关思考、904Token；初验不代替后续全量增量审计，0审计模型请求。各组2Judge跨组并行、native_v2生产原prompt/noGT/温0max2048/HTTPS直连保持。

活动观察：QA9f6a3f64不重挂；有限新单组观察e2e1b9e6-0076-4b06-bceb-eecd51f5ec6c（原恢复1worker）；大新单组观察aa97806e-e587-4e1d-8957-20525ff47116（恢复2large）。watch_judging按groups过滤attention，只读自己的组；原03a14470已reconciled，不重放原worker/旧目录或成功评分。后续先看实际batch/input/protocolSHA与在飞，保持活跃另一组，只补缺分。11月28北京12点按已处理/有答卷/有效分/无答卷失败/真实缺分报告，异覆盖均分不直接比较。

证据：候选audit/doubao-code-flash-memory-direct/full-1013/status-after-recovery2.json、judge/recovery-1/{failure-diagnosis,callback-03a14470-reconciled}.json、judge/recovery-2-large/{README,recovery-preservation,real-get-preflight,upload-verification,initial-http-verification,runtime-status,acceptance-partial,launch-registration}.json（README.md）、judge/recovery-1/limited-observer。原baseline/conditionfusion/119high/相册raw/Oracle/主树用户改动保持，0embedding，不清内存盘。002/005尚未结项；002正式10项含VIEW与图片/文字工具四项尚未完整交表，005七项有同83组合预算统计但独立预算/多模型/场景一键控制尚未验收，具体通过阈值未确认。

## 2026-11-27｜用户授权Flash自身相册旧代码全1013并同步Flash评分

用户明确要求旧Doubao代码、Flash自身相册，有限/大预算双任务各16并发全量，并补充“Flash模型打分，不要只答题不打分”。此新授权取代此前这两组16后暂停/不扩大的限制；原baseline/其他候选/condition-fusion/119high范围保持。目标北京时间2026-11-28中午前看到结果，12:00为本次取数点；原002/005及11/27报告安排未由此自动结项。大组沿原100模型/600工具，仍有上限，不称真正无限。

已沿现有801a7b（8305/8885，20模型30工具）和2db84c（8306/8886，100/600）run恢复派题，仅dispatch-control的pause_after_completed16→1013、concurrency16保持；32旧答卷/评分完整复用、不新POST/launch/prepare/复制库缓存。334历史产品源码远端SHA全部匹配，业务ffec2be+9363d4b/Planner/legacy/16K2048/模型关思考保持。首批新增实际HTTP有限67/大77全200/直连/关思考，两组实际请求时间窗各峰值16。QA只读观察wake9f6a3f64-6901-4408-8f6b-6b24304c359f有效，不重复挂。

持续评分新增follow_direct.py独立进程：两组各2Judge并发跨组同时、每30秒取新增已保存答案，UUID定位再固定qa_id/revision全content逐页read_revision，沿冻结score_saved/ProfileScoring/native_v2原prompt/noGT、Flash关思考温0max2048、HTTPS直连云端，Judge也不走18148。旧每组16成功按原stateSHA复制复用不重评；每批最多3次仅missing真实重试，失败history保留。一组失败另一组继续，不停止QA。源评分包172文件SHA/compile已验，不热改Agent。

初始评分wait8c071565-e263-42e7-b32b-34c2f660ec6f在GET列表投影缺execution_status触KeyError，0新JudgeHTTP/32成功保持。已用e8d4eb11修复：列表只定位已保存答卷、固定revision详情严格核execution_status；5回归/Ruff/compile通过，本机commit→独立恢复包SHA/远端compile→启动→push核源码。原阶段已reconciled，迟到只读不重放。活动Judge恢复1目录BASE/full-1013-judge-recovery-1、独立用户单元sentrix-flash-own-memory-full-judge-20261127-recovery1.service/PID285298，wait03a14470-0ecc-4b6b-ac10-8edd61f550be有效；另一失败初始目录不得复启。

00:23实测QA有限18/1013、大19/1013，均16并发/dispatch_paused=false/fatal=null；Judge已追平18和19，分别有效QS38.8889%和52.6316%（覆盖变化中，异范围不作公平对比），0当时已答缺分。初5新Judge真实HTTP已唯一匹配直连raw/requestSHA/完整响应JSON/usage/time，全200/关思考；剩余新增原包待终态增量验收，审计0模型请求。新代码6a9083e3→563cb534→b12f2aab→e8d4eb11已push；本轮无Agent业务源码改动/服务重启。

证据：候选audit/doubao-code-flash-memory-direct/full-1013/{README,intent,dispatch-before,dispatch-after,started-verification,runtime-verification,status-at-handoff,launch-registration,progress}.json（README.md）及judge/{failure-diagnosis,callback-8c071565-reconciled}.json、judge/recovery-1/{intent,package,remote-plan,upload-verification,remote-launch,launch-registration,started-verification,initial-http-evidence}。原源相册/18表/新旧/dev/shmDB与cache/答卷/raw/Oracle87.018756不删不重建，0新embedding。两AGENTS/T006已维护。

接手：既有活跃run/评分只attach；先读实际group/batch输入/协议SHA、scoring-state和HTTP原包，失败只续missing并保其他组及在飞成功。不要重放driver/旧output/QA或重评成功。QA终态与Judge终态分别回调，最后按共同UUID配对并报告全覆盖/有效QS/缺分、状态、预算/Token/时延。28日中午未齐按实际进度汇报，不取消在飞QA。002/005未整体结项。


## 2026-11-27｜Flash自身相册同16双预算评分及成本验收完成

32/32有效分全齐、0缺分：有限QS31.25%=5/16、大组50%=8/16。与历史同代码、同预算、同16并发且用Doubao相册相比，有限2改善1退化13持平（净增1题），大组2改善0退化14持平（净增2题）。历史Doubao同Flash裁判15有效7分=46.67%，新Flash大组共同15得8分=53.33%、3改善2退化10持平；历史另1无分保持，旧全量74.4097%不同范围/裁判不混比。

新Agent有限246HTTP/1509151Token/18视觉/245工具/均1309.30秒，大组451/3129038/30/451/均1987.20秒；换相册Token分别+9.67%/-10.97%。697实际HTTP逐call唯一raw全匹配、全200/关思考/HTTPS直连，48视觉图片载荷非空含SHA，Token按唯一raw去重；136/339本地PromptTooLong不计HTTP、health单列。固定qa_id/revision全content/trace分页read_revision采齐。有限14partial2failed；大2complete5partial9failed，其中两组各2题本地超长约31.3万Token超16K，大另7题终止码timeout、约3609秒（配置3600），不改写成wall_time_limit、不把failed直接作QS0。有限预算stop_code有9模型/1工具限额，大组均无；停止码与顶层9条step_budget_exhausted分开。

两组Judge各2并发、原生产score_saved/ProfileScoring/native_v2/noGT/Flash关思考温0max2048、云端直连。30真实JudgeHTTP（各15）全200/唯一raw/32334Token，另2程序评分；固定revision/完整答案fingerprint/原prompt/请求响应JSON/usage/time均通过。有限caf16348早验完整复用，大组971c707b已提前验收reconciled，迟到只读，不重放pipeline/QA/成功评分。e6cb354d已reconciled。修正大组分析脚本同预算scope_note为direct-large及pending=false，纯离线分析未重评。

只读保护复核：20旧PID中18个start ticks保持、13588/11836不存在；现有condition-fusion-large api/eval分别新PID202264/200089于11/26 23:38:02/23:36:57 active。未独立确认缺失旧PID归属，本次无服务变更，不将20PID全部保持写成通过。源18表复用准备阶段规范化核验，未重扫/重建库缓存或embedding，不清内存盘/raw。产品AGENTS另有磁盘回收任务记录，保留该任务结果，本轮未执行回收。

证据：候选audit/doubao-code-flash-memory-direct/review/{RESULTS,acceptance,agent-metrics,agent-raw-summary,agent-http-exact-verification,visual-payload-verification,paired-scores,protection-after}.json（RESULTS.md）及judge-large/{RESULTS,acceptance,score-summary,paired-scores,judge-http-exact-verification,callback-971c707b-reconciled}。697旧/新原包及答卷均保持，0审计模型请求。

当前两组16pause、未扩大1013；新相册局部改进未消除上下文及长尾，002/005未结项。原ea4413/f6ebb1各4QA与持续Judge344c03b8每组2继续，原wake不重挂；v6/limitedv2 83pause、v12 16pause、119high、Oracle及相册raw保持。下一步原已答增量补评按既有任务推进，11/27北京15固定报告数据/17交付。


## 2026-11-26｜用户授权Flash自身相册同16新对照

23:41有限先行评分已完成验收：16/16有效QS31.25%=5/16，0缺分；同预算上一轮Doubao相册25%=4/16，2改善1退化13持平，净增1题，整体质量仍低不接受扩大。14partial/2failed为Agent状态，独立于有效评分。15真实JudgeHTTP全200/关思考/16195Token，另1程序分；固定revision全content/trace、输入fingerprint、完整请求/响应JSON、usage/时间窗及直连raw唯一核对全部通过，0审计模型请求。judge-early-limited/{RESULTS,score-summary,paired-scores,judge-http-exact-verification,acceptance}已存，caf16348已提前验收reconciled，迟到只读；父QA回调e6cb354d仅新增大组取证/评分，有限16完整复用。旧全部分数和原运行保持。

23:39用户询问进度：GET核有限16/16已pause，大组9/16（其余7在飞），两组无fatal但尚无Judge分；有限已结束约9分钟，此前双组QA观察器等两组同时结束，评分尚未启动。现有限先行固定revision取全content/trace，再原协议每任务2并发直连Flash评分，新有效wakecaf16348-b601-4f4a-b453-60e68d36a062，目录judge-early-limited。大组原QA及wakee6cb354d保持，到终态仅补大组采集评分；须先查limited-early-judge-handoff及该评分状态，禁止重复有限任何成功采集/评分。原run/revision/答卷与全部旧分保持，0Agent新请求，有限9step_budget_exhausted/5answered_with_gap/2model_error为执行状态，不当QS。评分0覆盖时QS为空不记0。

首55个实际QA HTTP全200/enable_thinking=false/HTTPS直连，实际完成请求时间窗每组峰值16、跨组合32；两组原payload仅scope/独立URL/控制路径三字段变化，同16顺序及其余配置完全一致，见started-verification及configuration-comparison。

北京时间22:56:52新两run单次启动：limited20261126-225652-2026.11.17-atm-sources-addresses-current-801a7b、large20261126-225652-2026.11.17-atm-sources-addresses-current-2db84c，各16QA并发，目标同16后pause。503文件包SHAe38e1086/compile及真实配置/18表/20保护PIDticks通过，89a29157已push核SHA。首driver6be21024只在回执收集路径写错后退出（缓存实际写RAM根，prepare成功QA0）；保全部准备及失败证据，不重建库/缓存，恢复只取现有回执并首次发题，新有效wakee6cb354d-7e47-472b-af90-40d8cbf55c7a。6be回调已reconciled迟到只读。运行结果以checkpoint/started-verification为准，结束逐UUID/revision取全轨迹及原包后只新两组各2直连Flash评分。原相册32份Flash及历史15份有效分不重评。

唯一变化为使用Flash关思考冻结相册atm-flash-no-thinking-final-20261126-v1；历史334产品源码、Planner/16K2048、双预算20/30与100/600、各16并发、云端直连保持。新隔离端口8305/8885、8306/8886，DB/cache在独立/dev/shm，媒体只读共享快照，已有向量建缓存0新embedding，旧Doubao相册实验及其全部答案/评分保持。本机prepare_flash_memory.py仅调整新实例scope与路径映射、18表规范化核对，7项回归及Ruff通过；先commit→同步SHA/compile/实际验收→push核HEAD再单次QA，实际状态见候选audit/doubao-code-flash-memory-direct。新16后暂停，收全轨迹/原包并同Flash协议直连Judge各2并发，不自动扩大1013。原baseline与持续Judge344c03b8保持。


## 2026-11-26｜旧Doubao代码Flash双预算同16与同裁判对照验收

两组16均结束并暂停，完整48份新/历史答卷按UUID/revision读取全content/trace全部分页核read_revision。新有限0complete13partial3failed，大组1complete6partial9failed；早期仅5次失败的描述现更新为最终12次：5本地PromptTooLong终止＋大组7整题3600秒wall_time_limit。有限9模型额度触发，大组无模型/工具额度触发。原产品334源码/相册/6742邮件/Planner/16K2048及关思考保持；并发16与历史不同，时延不能单归模型。

Agent有限228HTTP/1376036Token/15视觉/230工具、大组491HTTP/3514580Token/26视觉/517工具；719请求按usage/cache/完整query或视觉问题/response工具ID/精确时间窗唯一匹配，全部200/关思考。旧视觉观察未存finish_reason，按实际已存usage/图像/视觉问题及时间唯一核对，无歧义；没有填造该字段。健康检查139/127单列，136/378本地超长预检不计HTTP；41视觉图像非空载荷SHA已保存。19MB原包已本机取证且远端保持，14保护PIDticks及旧5评分stateSHA全保持。

三组各2Judge并发跨组同时、原生产score_saved/ProfileScoring/native_v2/noGT/Flash关思考温0max2048，全部直连云端。44HTTP按responseID/完整request与response JSON SHA/usage/时间唯一匹配原包全200，合47939Token，另3程序分。有限16有效4分=25%，大组16有效6分=37.5%；历史Doubao15有效7分=46.67%、1execution_failed缺分保持不记0。共同15：有限26.67%/大40%/历史46.67%；有限0改善3退化12持平，大1改善2退化12持平。旧Doubao裁判15题40%保留，不混分。质量未接受全量，不自动扩大1013，002005未结项。

评分工具dd52ca84/6d605093本机3测试/Ruff/compile、commit/push后独立上传171文件包SHAeddd74a4并compile；源只用于新评分进程、不热更Agent。新评分wake4662862b已在当前轮提前验完并reconciled，原QA检查点acfb1833也reconciled，迟到仅读回执；不得重放launch/prepare/QA/评分。证据候选audit/doubao-code-direct/recovery-1/{review,judge-same16-1}/{RESULTS,acceptance,collection-receipt,agent-http-exact-verification,judge-http-exact-verification,score-summary,paired-scores}。原全量wakea38f0e0a/7a6f8cfa与持续Judge344c03b8保持，后续新增答卷由原任务补评；原成功评分不重算。


## 2026-11-26｜原双基线新增答卷持续评分恢复

此前771/296是固定快照任务，结束后未自动接入新增答卷。用户要求继续评分，本机新增follow_saved_judging.py并以4596252e验证提交push；3项只补缺分/复用成功/拒绝无效diagnostic回归、Ruff及compile通过。真实UUID定位/固定revision全content分页GET预检通过，初始limited862已答/771分缺91，large332已答/296分缺36。每组2个Judge并发，跨组同时；已实测各峰值2、跨组峰值4，成功payload关思考且无reasoning_content，旧5个state文件SHA保持。当前已完成批次统计见baseline-follow-1/started-verification.json，均分随范围变化，异覆盖不直接公平对照；所有新增HTTP唯一共享raw核验待终态。

沿原生产score_saved/ProfileScoring/native_v2/Flash关思考温0max2048/noGT，旧有限771和大组296完整复用；每批16，追平每30秒GET新增，仅缺分进入Judge。独立18158转10018148/24槽，终结只关自身forward；不改Agent/run/QA4并发/预算，不重答。新有效wake344c03b8-fe4d-4d24-82b2-42307a150fbb已注册，目标原chat01a20d13-6178-7312-b64e-a50c8a233ca5；不可重复启动。任一失败保留在飞成功、停止新增，读具体阶段只续missing。两个原run终态或11/27北京时间15:00取数截止结束回调；随后合并共同UUID公平配对、覆盖与有效QS，未评分不记0。原两全量wake及新直连旧代码实验acfb1833保持，后者与其Judge仍直连云端，不混入此原基线评分。



## 2026-11-26｜模型同轮工具组合触发旧上下文压缩缺口

三题固定revision逐工具核对完成，详见doubao-code-direct/recovery-1/trajectory-comparison/RESULTS.md。豆包Glasgow也有6次prompt_too_long、Porto83次，之前仅确认三月的表述已补齐；历史三题为1执行失败未评分＋2答案错0分。Flash在同一assistant回复并调搜索和group/place，最新search保护整轮，统计约22万Token无法丢弃，预览缩短也无效；豆包三月首步只统计，可整轮删除后恢复到2623Token继续，最终502。源码_round_trip_spans/_drop_oldest_tool_round_trip/_compact_latest_preview_round_trip与实际tool_calls对应；未改活动代码/协议/答卷，不重答，后续完整16取证评分保持。


## 2026-11-26｜直连Flash五次失败与历史豆包同16核对

五次失败均本地prompt_too_long：limited Glasgow236028Token、三月225613、Porto225685，large后三月/Porto同量级，旧上限16384；界面model_error不能归因云端或16并发。失败item及large三月固定revision trace/错误已保存，尚非全16完整取证，不重答QA。

历史豆包最终84baa3按16UUID核齐，16定义SHA一致；15有效分合计6（QS40%）、1缺分不记0。旧Judge豆包/scoring-v5，6正确9零分含鸡翅真实502；三月无分也有502与历史上下文溢出。新Flash仍待同协议评分，不能混裁判比较。证据doubao-code-direct/recovery-1/failure-and-doubao-same16.md及doubao-same16-historical-scores.json，原分/原服务保持。


## 2026-11-26｜新授权原Doubao代码Flash直连双实例

已实际部署且两组单次启动成功：北京时间21:30:49，limited fe7191（8301/8881、20/30）与large 6e07d2（8302/8882、100/600），各16答题并发，原Doubao scope，16K/2048/Planner原配置。334产品源码SHA与历史一致，502部署文件远端SHA/compile通过；18表逐指纹及14个既有保护PIDticks保持，0新记忆embedding。直连云端健康请求实际200/enable_thinking=false，HTTP压缩原包按组保存。

首次21:28两run仅预检失败：快照误带旧代码未提供的reasoning_max_steps，0 Agent QA。214fa88c本机验证提交后同步SHA/compile，移除该声明；历史100步常量不改，只重启新两空闲评测器，原失败证据保留于root，修复后启动证据在recovery-1。未重做prepare、库/缓存或原QA。运维代码214fa88c已push并远端SHA核对，当前QA活跃，完成以checkpoint与wake回调为准。


用户要求新建两个实例，以当时Doubao Lite代码/相册，仅替换Qwen3.8 Flash，有限20/30与大100/600预算各16答题并发，直连供应商，无本地网关。先沿用16代表题检查点，再据真实错误调整并发。本次授权取代原“冻结不启动新实验”要求，仅限新实例；原ea4413/f6ebb1、v6/v12与119high保持。

历史334产品源文件已对齐：331为ffec2be、3会话删除文件为9363d4b。已精确重建该部署，保16K/默认2048/Planner；相册为原Doubao记忆及6742邮件，不拿Flash相册冒充仅换模型。评测调度器30c67e74用于同UUID/16题自动暂停。新增进程内传输适配只做云端鉴权、原生关思考及原包保存，不引入监听/槽位/重试或改Agent逻辑。4项窄范围回归、Ruff及compile通过。

实例8301/8881、8302/8882；磁盘不足两份6.8GiB库，独立DB/cache放专属/dev/shm，答案/完整轨迹/HTTP原包落/home并回传本机。18记忆表与历史源库指纹逐一保护，0embedding。产物候选audit/doubao-code-direct、源码deploy/photobench/20261126-doubao-code-direct；两组已实际启动，QA回执见recovery-1/launch.json。原豆包74.4097%与新Flash Judge不同裁判，需分开说明。

实测两份独立DB各16个running turn；首64实际QA HTTP全200/关思考，基于原包started_at/finished_at，每组峰值16、跨组峰值32，全部云端HTTPS。证据recovery-1/{started-verification,actual-concurrency,limited-started,large-started}.json。16完成后自动暂停，再取固定revision完整轨迹与直连Flash Judge；不自动扩大1013。初始502文件manifest保留，prepare运维helper后续修复SHA另见runtime-repair-upload-manifest，334产品源文件与评测源码仍按初始manifest核对。

## 2026-11-26｜原limited771全部评分验收完成

固定771题快照现771/771有效分齐，QS43.61929467%，0缺分/0待复核；按qa_id/evaluation_turn合旧83＋共同新增213＋额外475，互斥且精确覆盖771，无重复计分。QS含列表小数分，不转换整数答对数。最后76新增有效：64真实Judge HTTP唯一raw全200/关思考/54935Token，另12程序分；原399完整成功结果、原输出SHA及428历史文件SHA保持，旧209/137/71成功原包未重核。额外475累计410真实HTTP、382187Token（含此前2无效尝试），67程序分；生产公式/提示词不改、失败history保留。callback-e7fb0797已reconciled，不能重放。

这771份Agent状态complete193/partial548/failed27/blocked3，执行记录均已终结；评分覆盖与Agent成功分开。最终RESULTS/acceptance/merge-integrity/score-summary/scored-answers-771.json/scores-771.csv见候选audit/flash-judge-20261126/limited-snapshot-771；最后原包见recovery-2/judge-http-exact-verification。Judge为同家族Flash关思考/温0/2048/native_v2/noGT/每任务2并发，未作人工质量验收。共同296公平比较仍limited42.5338%、large49.4369%，51改善31退化214持平；不同771/296范围不直接比较，Planner都开且双上限同时改变不能归因Planner。

只读核原全量最新limited799/1013、large313/1013，均30c67e74/4答题并发/worker alive/fatal=null；原a38f0e0a/7a6f8cfa有效wake不重挂，不重答QA/部署/改并发。新答卷不混入固定771，可待原全量终态继续按缺分补评。v12仍16pause、无新全量候选launch，002005未结项、v6成熟诊断证据保留与11/27北京15固定数据17汇报保持。保护119high、原服务与相册/raw/答卷，0embedding，不复制库缓存或重做旧归档转存快照。

## 2026-11-26｜有限771已695有效，仅续最后76缺分

limited-snapshot-771/recovery-1本轮处理157，其中156有效、1Judge自相矛盾拒收、75未请求。475集合累计399有效；771累计695有效/76缺分，有效QS均分43.2093%，未分不记0。失败响应accuracy=true而core_match=false并列missing店名，生产冻结公式严格拒收，未改评分解析/提示词或擅自推分。137新Judge HTTP已逐response ID及完整请求/响应SHA、usage/时间唯一raw匹配，全200/实际关思考，共130343Token，另20程序评分；原209及共同补评71原包直接复用。

原243完整成功结果、原目录状态SHA及旧428评分文件SHA保持。recovery-2已复制399成功及完整失败历史、输入协议，仅续76（1真实失败＋75未发），有限评分2并发，独立18159只本任务使用；启动以launch-registration/stage-started为准。最终771合旧83＋baseline-common-1/recovery-2的213＋limited-snapshot-771/recovery-2的475，两个旧475目录不重复叠加。callback-0e4422f4已reconciled，迟到只读。共同296 limited42.5338%/large49.4369%保持，异范围均分不直接比较。

证据见候选audit/flash-judge-20261126/limited-snapshot-771/recovery-1/{RESULTS,score-summary-partial,limited771-partial-summary,acceptance-partial,local-integrity-partial,judge-http-exact-verification,failure-diagnosis,callback-0e4422f4-reconciled}及recovery-2。原双全量wake/业务/各4并发、119high及相册/raw/答卷保护保持，0Agent请求/生产代码修改；无新全量launch，候选冻结、002005未结项及11/27截止安排不变。

## 2026-11-26｜共同296评分齐，有限771保留539分续缺232

原limited-snapshot-771任务a022a30f已核：处理244题中243有效、1失败（Luxor酒店响应为普通文本、缺少boolean accuracy）、231未请求，剩232。243有效均分43.6851%；35程序评分，209真实Judge HTTP全200/关思考/196909Token，逐response ID及完整请求/响应SHA唯一raw匹配。保存全部原响应、失败及243完整成功结果；scored_this_invocation是处理数，不能写成成功244题。旧428评分文件SHA、475固定revision全部答案及原意图118成功结果保持。

此前limited缺88的recovery-2已自动接续并完成，保125原成功、只新增88有效；71真实Judge请求全200/关思考/68474Token唯一raw通过，另17程序评分。共同296现两组全齐：limited QS42.5338%、large49.4369%，差6.9032个百分点，大组51改善/31退化/214持平。不能用此Planner均开、双预算同时变化的比较归因为Planner或单上限影响。该callback ac27e27b已提前验收reconciled，迟到只读回执。

有限771当前539有效、232缺分，已评均分43.0528%，未分不记0。limited-snapshot-771/recovery-1复制原475完整输入、协议、状态及失败历史，只补232，保持有限评分2并发；原目录243不重算。最终合parallel-3/baseline-limited旧83＋baseline-common-1/recovery-2的213＋本次recovery-1的475。启动以launch-registration/stage-started为准；不能重放原pipeline或原output。

用户问Planner与全量，已回复同16/83证据：v6同83 QS61.45%/65476129Token优于原large，v12同16 QS56.25%/7590763Token未超过v6的62.50%/4041482；目前无同协议Planner开关对照。建议v6作为后续全量验证候选，尚无新全量launch，当前不扩大任何候选或改变冻结方案。原全量wake/30c业务/各4并发、119high、相册/raw/答卷与原保护进程均未修改。002/005未结项，11/27北京15固定数据、17汇报保持。

证据：候选audit/flash-judge-20261126/limited-snapshot-771/{RESULTS,acceptance-partial,local-integrity-partial,judge-http-exact-verification,failure-diagnosis,callback-a022a30f-reconciled}及recovery-1；baseline-common-1/recovery-2/{RESULTS,acceptance,score-summary,paired-scores,judge-http-exact-verification,callback-ac27e27b-reconciled}。新阶段仅本机评分，无生产源码改动或服务部署。

## 2026-11-26｜共同296评分大组齐，有限88缺分定点接续

wait d104c340结束为needs_review：large新增213/213成功，合旧83后296题QS49.4369%；limited新增125成功、1评分格式失败、87未请求，合旧83后208/296有效/88缺分。原302次HTTP全部唯一raw匹配、全200/实际关思考/298681Token，1次返回题目列表而非boolean accuracy，严格拒收并保留原请求；不能把HTTP成功当分数成功。原428分及494采集回执/426新答卷SHA保持。共同已评分208题暂为limited40.3846%/large48.5577%（38改善21退化），完整296配对待补，不混不同覆盖均分。

运维只读核验helper a80b0c6f新增显式核对原内容JSON有效性，6回归/Ruff/compile及独立远端SHA/真实302原包通过，未改生产评分或原prompt。额外475题已固定revision采齐并自动接上评分；有限组仍2并发。recovery-2复制limited213完整输入/状态、保留125成功及失败历史，仅补88缺分，等待475 pipeline终态后启动；原large213不重评。最终771合旧83＋recovery-2的213＋独立475，并分别报告覆盖/有效均分/缺分。回调d104c340已reconciled，原全量wake/业务版本/并发、候选冻结和截止安排保持。详见候选audit/flash-judge-20261126/baseline-common-1/recovery-1/{RESULTS,acceptance-partial,score-summary-partial,paired-scores-partial,judge-http-exact-verification}及recovery-2。

## 2026-11-26｜用户确认有限771答卷全部Flash补评

用户侧聊明确确认已完成771题快照全部用Qwen3.8 Flash关思考Judge、每任务2并发，并授权转主聊落实。范围固定为原83成功分＋共同296任务新增213题＋额外475题，按冻结1013定义排序且三个UUID集合互不重叠。原limited213补评与large213任务保持，不重发或修改；新增475先并行GET采集，等待当前limited评分组终态及在飞结束后接续评分，有限组整体保持2评分并发，large独立继续。额外评分用本机独立18159转同24槽网关18148，协议仅隧道URL改变，Flash关思考/温0/max2048/native_v2/noGT完全相同。

新增采集helper bcefc10f本机Ruff/compile及既有UUID移动3回归通过，真实额外题GET完整content/revision预检通过，未改100/119服务。旧428分SHA保护，意图时当前limited213中118个成功评分按完整结果对象保留；新增475不含任何已分配题。输出候选audit/flash-judge-20261126/limited-snapshot-771；启动以launch-registration及pipeline-started为准。最终单列771题评分覆盖、有效QS均分/缺分，未评不记0；共同296同题对照另列，不直接比较不同范围均分。原Agent QA/4并发/版本及全量wake保持。002/005候选冻结与11月27日15时固定数据、17时汇报保持。

## 2026-11-26｜共同296题采集恢复，成功答卷保持

wait e488adff失败在GET采集阶段，Judge0请求：原运行中列表index变动，qa_id核验拦截错位。两组新增213题其实全部采齐，原494回执及426新答卷文件完整保持；仅按UUID重新定位并固定revision补核limited24/large74份旧答案，旧83的答案fingerprint和全部428评分文件SHA保持。恢复helper d80408e7仅本机采集工具，3回归/Ruff/compile与真实98项补核通过，无远端业务改动。原失败记录保留、callback-e488adff-reconciled已存。

恢复1输入为各213新题，沿冻结关思考Flash/native_v2，每组2并发/跨组同时；旧166基线分不重评。评分登记与启动以baseline-common-1/recovery-1/{launch-registration,stage-started,started}为准，完成后动态核实际HTTP数/程序评分和唯一raw，再合并旧83形成共同296题比较。原全量wake及4并发、候选冻结/11月27日15时数据快照17时汇报保持；不重放QA/旧pipeline、不扩大83。详见候选audit/flash-judge-20261126/baseline-common-1/{failure-diagnosis,callback-e488adff-reconciled}及recovery-1/{README,input-validation,collection-terminal,original-collection-preservation}。

## 2026-11-26｜v12评分验收，转共同296题增量补评

v12同16 Flash Judge已齐9/16=56.25%，0缺分；15次真实Judge HTTP按response ID与完整请求/响应SHA唯一匹配共享raw，全200、实际关思考/温0/max2048、22626Token，另1列表程序评分。旧412份评分文件逐SHA保持，累计428份有效分。回调a3d36490已reconciled；评分证据见候选audit/flash-judge-20261126/v12/{RESULTS,acceptance,score-summary,paired-scores,local-integrity,judge-http-exact-verification,callback-a3d36490-reconciled}。对v11无改善/1退化（2022三月下旬漏Great Yarmouth），对v9/v6同16各1改善/2退化；Agent Token7590763较v11仅低2.16%，综合效果未通过，继续保留v6同83成熟候选，不新增v13/v14或扩大83。002必要送图、观察及答案使用分别核验，005限额触发/完成/质量/时延分别报告，均未结项。

20:27附近只读核原limited771/1013、large296/1013，均30c版本/4并发/running/fatal=null；原有效wake a38f0e0a/7a6f8cfa保持。固定两组list cap取共同296题（按冻结1013定义排序）；各复用旧83成功分，只新增213题评分；limited其余475已答未配对单列。新流程见候选audit/flash-judge-20261126/baseline-common-1：collection-intent/scope/collector-validation/real-get-preflight/source-verification。采集仅GET，每题固定qa_id/revision，所有完整content分页核read_revision，旧83答案fingerprint保持；每组2评分并发/跨组同时，沿原关思考Flash native_v2，旧428分SHA保护。登记前状态为准备，启动与wait只以launch-registration和pipeline-started/started为准；失败保留回执，只续缺阶段/缺分，不重放driver或答题。

截止北京时间11/27 17:00的收敛计划不变：00:00冻结方案，15:00固定报告数据。005同83预算报告已具备可交付数据；新增共同题补评完成后合并旧166分作公平比较，未答/未分单列，不承诺大组1013截止前齐。保护原服务/119high/相册/raw/答卷/Oracle及主树修改，无新部署/QA/embedding或复制库。

## 2026-11-26｜v12同16取证完成，收敛002/005汇报

v12 run86411d／8ac4fa44已16pause，4complete/12partial/0failed。全16固定revision完整content/trace分页read_revision通过；309HTTP唯一原包全200/实际关思考，Token7590763、20去重视觉、351工具、41本地预检不计HTTP，12PIDticks保持。20视觉原包均含非空图片载荷；原代表Q052图已送但视觉仅复述问题，答案数值由OCR支持；Q117正确型号/£59有OCR与视觉来源，整段质量待评。62真实读取引用回显一致。17条件更新有2次无更新错误、4语义核验实际触发（v11为0），但紫裙购买条件被重解释、角色/anchor格式错误及ACL94搜仍未解决，不能接受整体效果。新16 Flash Judge输入/协议SHA已核，旧412成功分复用；有效登记见候选audit/flash-judge-20261126/v12/launch-registration.json。回调132cf6b9已reconciled，无QA重放或扩大83。

005同83预算影响已整理：limited20/30→large100/600的模型/工具/搜索限额42→5题，QS31/83→32/83（9改善8退化），Token17026623→105456493、均时391.6→1134.5秒，failed3→21；wall_time_limit和timeout分别保留口径。见候选audit/requirement-005-budget-review/RESULTS.md与逐题配对。两种上限同时改变，不能称单因素验证；002/005未结项。20:18附近真实原全量limited763/1013、large288/1013，均4并发/worker alive/fatal null，原wake a38f0e0a/7a6f8cfa保持。

截止安排保持：本轮v12验完评分即整理候选，不叠加新业务版本；11/27北京00:00冻结方案、15:00固定报告数据、17:00交付。下一步验新16分与原包，按共同已答UUID增量补评原全量，复用旧83成功分。保护相册/raw/18表/12PID/119high/Oracle及主树用户修改，不重做转存归档快照。

## 2026-11-26｜按11月27日17点截止收敛交付

用户提醒不足24小时。20:05北京时间真实核原limited755/1013、large284/1013，各4并发/worker alive/fatal null；v12 15/16、2并发。原大组按整轮平均速度无法承诺截止前1013完成。收敛为005已有同83预算影响配对、002 v12同16及原始代表原图链路为确定交付，现有全量继续并优先固定已完成答卷补评，15:00冻结数据、17:00汇报；候选00:00冻结，不连续新增业务版本，不自动扩大83。v6同83质量+降耗证据保留作候选，v12须按实测决定，未通过如实报告。详见候选audit/deadline-20261127-plan.md及deadline-20261127-status.json；无重启/新QA/修改原并发。


## 2026-11-26｜重读用户原始002/005需求，纠正目标缩写

用户要求回看原始需求。本轮通过read_thread逐页读到原始用户完整消息01a20d25-e050-7411-ad86-f2e308b517ab，已原样保存候选audit/original-requirements.md；对照结论见original-requirements-review.md。002原问题是必要回看不足造成视觉信息混淆/补写，应核工具准入、真实送图和观察正确使用，比较回看覆盖/混淆率/QA及成本；重复看图减少只是其中一项改进。005原问题是模型决策/工具限额造成取证或回答中断，应分别控制预算比较触发率、完成率、准确率与时延，并形成场景配置；降Token和查询条件优化是后续认可手段，不能替代原目标。

后续用户已明确本轮Flash/ATM1013、有限20/30与大预算100/600、系统reasoning及Planner保持、模型关思考，Judge改关思考Flash；这些有效变更继续执行。跨模型与记忆详细程度的独立验证未完成，场景一键控制不报已验收。原全量与v12继续，不新发QA/改预算/重启/扩大实验。本轮仅读取原始需求和维护记录。


## 2026-11-26｜v11评分齐，准备证据引用修复v12同16

v11固定16份评分齐，QS62.50%（10/16），对v10改善1题、无退化；对v9/v6同16均持平但各2改善2退化。15次Judge HTTP唯一原包核验全200、实际关思考/温0/2048，共23958Token；另1列表程序评分。旧396分保持、审计和评分均无新Agent请求，回调ae075b9c已reconciled。v11已知Agent Token7758570较v10至少多42.48%，1超时usage未知，综合降本未通过，002/005未结项。

引用回显及同对象纠错691f6c7a已push，业务271回归保持；新增parallel-v12 stage只允许已暂停的v11 run5c2604，保留16答案和18表，复用large-v10-protected.json的12PID记录。部署监控30项及Ruff/compile通过。准备独立8300/8880同16复测，不扩大83，原基线/119high保持。执行阶段以候选audit/v12-large-rerun实际回执为准；当前尚未部署或新QA。

评分证据：候选audit/flash-judge-20261126/v11/{RESULTS,acceptance,score-summary,paired-scores,local-integrity,judge-http-exact-verification}。复测重点核真实引用进入条件语义核验、对象范围、必要条件保留和实际成本；不能依据supported标签接受质量。


## 2026-11-26｜v11同16取证完成，证据调用编号阻塞补证

run 5c2604／9dbf3ffc已16题检查点暂停，4complete／12partial／fatal=null，真实GET核产品health、run与active-work；逐题qa_id／固定revision、全content及trace分页read_revision通过。旧v10十六答SHA、18表及12PID在部署验收保持；本轮只读取证，无新QA或部署。回调8831cd14已reconciled。

314真实HTTP全部唯一raw匹配（293主含1超时重试＋21视觉）：313为200，1 ReadTimeout无状态／usage，不能报全200。已知Token7758570含截断原包补75626，超时无usage单列，较v10至少增加42.48%；工具363／本地预检31不算HTTP。模型预算逐题与含重试实际请求一致。helper支持条件核验JSON和无状态超时，8回归、独立ops-http-conditions-67ae0cde的SHA／compile与真实314包验收通过，不重核旧266成功包。

38次条件更新全部失败：26未匹配已读证据、7缺引用、4条件格式错误、1更新对象错误；新增query_conditions语义核验0，不能称闭环实际生效。模型多次自造read_photo_text_1等调用编号，读取结果正文未给可复制引用，失败反馈也仅统一报错。字段核验8／时间核验10仍实际执行。修复在RunTurn给三个读取工具的成功结果和保存轨迹回显evidence_ref（真实call_id／result_set_id／asset_handle），工具说明要求复制；引用错误时返回同对象当前回合确定读取的available_evidence_refs，仍必须连续原文及语义核验。引用元数据不计新证据，防止新编号重置停滞；未读／uncertain／跨对象仍拒绝。271回归过，Ruff／compile通过，尚未部署，保留v11现场。

Flash Judge新16输入已核固定revision／答案SHA、同1013定义fingerprint与原native_v2协议；只补v11，旧396成功分保持，每任务2评分并发、关思考温0输出2048。评分启动及有效wait以flash-judge-20261126/v11/launch-registration.json为准，当前质量待评。评分与Agent完成状态分开。002／005未结项；16不扩大83，按新分和实际引用衔接继续独立复测。原双全量wake a38f0e0a／7a6f8cfa及119high保持，不重复挂；原网关24槽、源相册／raw／Oracle与主树修改保持。

产物：候选audit/v11-large-rerun/review/{RESULTS,acceptance,summary,paired-metrics,collection-receipt,live-site-verification,v11-http-exact-verification,condition-update-diagnosis,helper-upload-verification}；flash-judge-20261126/v11/{inputs,input-validation,protocol,run-scoring}。下一步评分回调核实际请求与同16配对，再用已验证引用衔接代码适当复测；不得重放v11driver／POST／复制SQLite缓存。


## 2026-11-26｜v10评分验收及条件证据闭环修复

v10目标16/16评分齐，QS56.25%（9/16），对v9 62.50%下降6.25个百分点。改善猫视频，退化Porto第三天和蜂蜜总量；对v6同16也少6.25个百分点。15次Judge HTTP按完整请求/响应SHA、response ID、usage及时间唯一核raw，全200/关思考/23386Token，另1列表程序评分。旧380分保持、新Agent0，候选audit/flash-judge-20261126/v10/{RESULTS,acceptance,paired-scores,local-integrity,judge-http-exact-verification}完整，回调7892已reconciled。v10 Token5445454对v9仅降2.28%，综合效果不接受，002/005未结项。

本机修执行未落实条件的补证入口：不再仅认Planner pending；条件更新必须对应原dimension/role/anchor/relation，必要性保留。condition_evidence显式给本回合已读同对象的call_id和连续quote，读取不确定/跨范围/错对象/改写原文拒绝；一次核对整批条件语义，模型HTTP计共享预算并存完整debug/usage，缺证据或故障保留条件。商品价格不自动证明用户购买，最早照片不证明旅行第一天。事件/内容地点的确认仅绑定证据素材并筛选候选，原必要条件保留供精确统计；明确拍摄日期可在核验后形成全查询筛选。错误角色和anchor返回具体待补条件，更新原子提交。

256相关回归通过（245业务含新增证据/范围/预算测试，11部署与监控）；Ruff和compile通过，5模块mypy仅run_turn两项既有Message/ChatMessage错保持。新增v11独立部署stage只允许暂停v10 d11fd6，使用现12进程保护清单，保留旧16答/SHA及18表。v11只同16暂停、不扩大83；用户已授权继续修复复测。预检已核v10暂停、16固定revision与答案SHA保持，home14.65GB，当前尚未发v11 QA。下一步本机提交后同步SHA/compile，验独立部署再同16实测；新增核验成本必须计入比较。


## 2026-11-26｜v10同16题真实复测与原包验收，接Flash补评

wait6980f975已completed，run d11fd6同16逐UUID齐并dispatch_paused，3complete／13partial／0failed、fatal=null。f1dd6070局部部署验18表／旧16答SHA／12PID并push通过，原实验未切。固定revision全content／trace分页取证通过，266HTTP（239主＋27去重视觉）唯一raw全200／关思考／配置一致，Token5445454，工具296，14本地预检不作HTTP；原包核验无模型请求。对v9 Token5572245仅降2.28%，对v6同16的4041482仍高34.74%，不能据成本称完成。

四道字段题全部8字段保留真实引文、条件缺口仍ambiguous；13真实HTTP请求证新提醒送达4题，第一次字段核验后补看次数v9的5→v10的0。但全16视觉调用25→27，事件条件补证失败后继续搜索，仍有全局无效消耗。event resolved／evidence_anchor_required／只接受pending闭环待修，不能放宽必要人物和事件条件。Flash Judge同协议16份输入与旧1013定义SHA已固定，每任务2并发，已登记wake7892d405-33bb-4147-913e-647d50473a07只新评v10，旧380成功分保持；002／005未结项。见候选audit/v10-large-rerun/review/{RESULTS,summary,collection-receipt,v10-http-exact-verification,mechanism-followup,reminder-raw-delivery}与flash-judge-20261126/v10。旧回调已reconciled，不重挂QA。


## 2026-11-26｜v10复测任务已登记

独立8300／8880的部署与同16复测流程已交wake，wait `6980f975-2d81-4d1b-b91b-1abd7d38ceaf`；源码f1dd6070（含379a22b5字段修复）已本机提交、543文件远端SHA／compile通过。当前以audit/v10-large-rerun实际deployment与first-sixteen回执为准，任务登记不当作QA已完成。部署验18表、旧16答SHA和保护进程后push再单次发QA，16后暂停；失败只续失败阶段，不重放driver。

上传预检曾被旧intent早期PID1941349拦截，未部署／QA0；systemd日志确认limited API于02:53已换1955697且NRestarts0，原30c版本和答题正常。旧intent／失败上传包保留，v10专用protection文件固定当前12进程：保留9个仍在旧进程并补实际limited API／eval和24槽gateway。未修改原实例或移除保护检查。两原run本轮只读核limited637／large230，仍running／fatal=null／4并发。home约16.27GB，保护服务保持。

## 2026-11-26｜用户授权379字段修复同16题复测

用户要求拿已推送修复代码真实复测并继续002／005。v10只在独立8300／8880复测同16；复用既有SQLite／缓存和冻结关思考相册。v9 run aa3735已GET核16暂停、fatal=null、固定revision完整答案16份SHA保持，归档仅处理997未执行调度。新增parallel-v10部署stage只指向aa3735，28部署监控回归／Ruff通过；业务修复379a22b5原121回归与离线8原响应验证保持。部署前home真实16.45GB可用，独立相册、原baseline／v6／119high与保护服务保持。

本次主验引文保留和条件缺口后是否重复读同字段，仍保留未落实人物／事件条件；event resolved与evidence_anchor_required闭环另待修，不混进本次变量。Agent2并发、100／600、100步3600秒、Flash关思考128K4096温0retry3，首16暂停；完成后锁qa_id／revision全轨迹、原包HTTP和含视觉Token，再用既有Flash Judge关思考温0输出2048／任务各2并发评分。旧380成功分复用，不重算；质量与成本分别比较v9和v6，002／005未结项。详细阶段以候选audit/v10-large-rerun/{preflight,launch-plan,upload-verification,deployment,first-sixteen}为准；当前仅预检，尚未部署或新QA。


## 2026-11-26｜七组380评分验收，v9未优于v6，字段条件缺口分离

Flash Judge parallel-3 wait ef347831已完成并核原日志：380/380目标分数，复用182成功项逐内容保持，仅补198；349次真实Judge HTTP以response ID、完整payload/response SHA、usage和时间唯一对应原包，全200、实际关思考，459426Token；31份列表由程序计算。每任务各2评分并发，实测四组同时/峰值8Judge；网关24槽，Agent并发及答卷保持。生产summary的1013分母不当成目标缺分，未评不记0。评分证据接受，002/005未结项。

同83原large→v6 QS38.55%→61.45%（21改善/2退化）、Token105456493→65476129（-37.91%）；原limited→v2 QS37.35%→62.85%（28改善/6退化），Token17026623→23643330（+38.86%），有限版未达降本。同16原large/v6/v7/v8/v9分数为43.75%/62.50%/43.75%/56.25%/62.50%；Token17377243/4041482/3851311/9049374/5572245。v9对原large少67.93%、对v8少38.42%，但对v6多37.88%且分相同，不能称最新版更优。16/83均诊断子集、同模型Judge，不外推1013或人工质量。v9对v6改善Porto、退化Ryanair；对v8还改善Honey、退化三月下旬。Porto虽答案得分，事件起点推导仍未解决。

v9完整292HTTP已精确唯一核原包，全200，Token5572245；helper仅新增field verifier JSON query精确匹配，6回归过，原usage/时间/cache/工具ID歧义检查保持。Judge专用只读helper3测试通过，独立远端ops目录核SHA/compile，无审计模型请求，无活动业务部署。原成功取证及评分未重算。

四题8核验/10字段原始debug已按固定revision读取，所有引文实际匹配；源搜索answer_eligible=false让read facts带query_conditions，旧提示词未送这个状态、解析又抹掉引用，随后要求重复读图。另有事件state=resolved仍编译evidence_anchor_required，而更新只接受pending，导致状态无法销账。本机修复379a22b5已提交push，保留真实引文、显式传未落实条件、字段继续ambiguous，提醒转向条件证据，不因该缺口重复读同字段；121回归、Ruff/compile/domain mypy及8原响应离线重放过。必要人物/事件条件保留；当前修改未部署，仍需按候选与requirement落实证据确认，再处理Ryanair和三月退化后同16实测，不扩大83。

产物：候选audit/flash-judge-20261126/parallel-3/{RESULTS,acceptance,score-summary,paired-scores,paired-costs,local-integrity,judge-http-exact-verification}；v9-large-rerun/review/{summary,v9-http-exact-verification,condition-gap-review,condition-gap-replay,validation-followup}。原两全量有效只读wait a38f0e0a/7a6f8cfa保持，不重复挂；home最近1.74GiB，额外存储路径仍待用户回复，未迁数据或删除raw。119high与原保护服务、Oracle及主树修改保持。

## 2026-11-26｜原large同次磁盘告警已核，216题继续

6c93e821与3960ff5e为同一秒home低2GiB告警，原large观察器于214题退出，未停止worker。现真实GET核f6ebb1已216／1013、30c67e74／4并发／running／fatal_error=null，active-work.worker_alive=true；数据和答卷保持。复用已验证只读终态观察器，以large独立新output接续，不重复limited观察器、不POST／重启／重答。新wait见双基线audit/large-full-monitor-after-disk-alert-registration.json；原2GiB警告保留，进一步低1GiB或终态再通知。存储问题与limited共用，仍等待用户额外持久存储路径，不重复询问或迁移旧数据。


## 2026-11-26｜原limited观察器再次低盘告警，worker继续

3960ff5e精确日志为disk_below_2GiB：593答时home余2142400512字节，仅观察器退出。重新GET核原run ea4413仍30c67e74／4并发／running／fatal_error=null，598／1013，active-work.worker_alive=true。large的worker也存活。主要空间为活动产品数据库与split-results SQLite：原limited约3.08GB＋0.70GB，large约3.84GB＋0.43GB；无>100MB WAL可直接释放。home约2GiB、root约1.7GiB，可清理包缓存仅数十MB，不足以解决后续增长。

四旧gzip早已本机转存，不重复处理；活动库／raw／答卷／相册保持，只读诊断无远端数据修改。已询问额外持久存储路径，等待资源信息。新只读终态观察器记录已报告的2GiB警告，原run终态或磁盘进一步低于1GiB再通知；该阈值仅控制通知，不改变worker或答题调度。新wait／output以limited-full-monitor-after-disk-alert-registration.json为准，不能重放旧watch或发QA。Judge按新Flash政策保持，原83分复用，整1013终态后补其余缺失，待分不记0。


## 2026-11-26｜24槽与按请求思考参数已上线，Judge并行补评交接

100共享18148已在inflight0边界于15:55:03优雅重启，实际24槽／默认enable_thinking=false／thinking_request_override=true；gateway.py SHA328461c1，源码与远端编译通过，提交cc8e2c14已push。只有网关及其配置／优雅退出dropin变更，活动Agent业务和答题并发保持。119的18138仍true／high／8槽，未修改。证据flash-judge-20261126/gateway-capacity-24/{acceptance,terminal,idle-boundary,source-verification}.json。

新parallel-3冻结七组380份；复用原v8 16＋原large83＋v6 83共182份评分，剩198份只补missing。每组各2并发，七组独立同时调度；单组失败保存另一在飞结果，其他组继续。Judge仍qwen3.8-flash关思考／温0／2048／原提示词与无GT图及元数据，Agent0新请求。实际启动／wait见parallel-3/launch-registration与started；不能重放旧recovery-2。

本机客户端修复含allow_chat_template_kwargs=false时将显式思考参数送入原生字段；只提交本机，不热更冻结Agent。网关11项／评分并发5项通过，客户端相关回归通过；整模块两项预算失败用旧HEAD的_post复现，保持原失败。本轮不据成本或supported标签接受002／005质量。v9完整16固定revision取证已完成，4complete12partial0failed，292预算HTTP／294工具／5572245Token待原包唯一核验；字段仍有引用／条件状态问题待本轮评分后继续定位。


## 2026-11-26｜思考参数按调用生效，high配置只读核验

用户进一步要求共享入口支持思考开关覆盖：网关原强制关思考改为原生enable_thinking优先、模板参数其次、服务默认最后；兼容thinking enabled/disabled并统一预算格式，实际开关／来源／预算／强度写原包日志。客户端角色extra_body原先覆盖显式模板参数，已调整合并顺序并让本次enable_thinking／thinking_budget覆盖角色同名默认。系统reasoning仍与模型thinking分别处理。

119的18138网关真实health为enable_thinking=true／reasoning_effort=high／8槽／inflight0，源码明确开思考并用max_completion_tokens。保持119服务及high相册原样。100共享入口准备24槽、服务默认false，现冻结QA角色和Flash Judge显式false保持。网关变更与扩容合并一次优雅切换，不部署活动业务客户端。新回归覆盖双向开关／默认／原生与模板优先级／预算与非法值。聊天客户端全模块两项预算断言失败须与原HEAD复核，不能报全过。


## 2026-11-26｜Judge按任务各2并发，共享网关扩容

用户明确要求每个测评任务各2评分并发，多个任务同时评分；只续缺失，Agent并发保持。原串行补评在组边界交接，v8 16／原large83／v6 83共182份完整成功评分复用。原recovery-2最后FileNotFoundError来自预置交接目录，不是模型故障。新score_saved支持独立线程池、失败停本组新调度且保存另一在飞成功；156相关评分测试通过。新parallel-3准备加入v9固定revision16答，共380份。

18148是实验附加转发层，8槽由operate.py设置，不是供应商已知硬限制。真实配置／源码SHA／unit已核，最近500HTTP全200。计划提升至24槽：等待空闲边界，Uvicorn优雅退出且取消systemd强杀期限，保护已接受请求；源码不热改，Agent答题并发不变。实际完成以flash-judge-20261126/parallel-3及gateway-capacity-24回执为准。


## 2026-11-26｜Flash Judge结构化依据解析修复，保留已评分项

恢复1实际9次HTTP全部返回，前8题评分成功，第9题以对象返回Hall E／Hall F矛盾依据，被旧仅字符串校验拒绝；不是供应商或连接失败。新增无损格式转换，把非空依据对象存成完整JSON文本，原响应保留；核心匹配／遗漏／矛盾的评分一致性公式保持。154评分相关回归、Ruff／格式／compile／该模块mypy通过。恢复2先用原第9响应离线经过生产评分逻辑解析，保留前8有效项与原失败历史，再续其余缺失，不重发9个已返回HTTP。

独立补评在本机读取新提交源码，100活动实例不部署。已复核v9 driver的Git检查和push均在QA启动前完成，后续只运行watch；因此解除本机HEAD等待限制，可提交本轮解析修复，v9运行源码仍固定5c45b791。候选audit/flash-judge-20261126/recovery-2保存新恢复证据，旧失败目录保持。

## 2026-11-26｜用户授权Flash Judge关思考，替代等待豆包

补评首个wait275ff213在SSH共享转发的进程归属检查处退出，尚无Judge请求／有效分。共享master保持，只取消本任务18158转发；恢复改用独立SSH并实测models入口／进程存活通过。新输出flash-judge-20261126/recovery-1复用原输入／协议SHA，原失败包保留，不能重放原driver。

当前待评分统一改qwen3.8-flash，enable_thinking=false、温度0、输出2048，保留atm_qs_v1/native_v2原提示词和无GT图片／元数据规则。此明确指令取代此前“11/30恢复前不换Judge”的等待要求；豆包失败记录与历史有效分保持，新结果独立标明模型，不与旧Judge分混合。政策入口候选audit/judge-policy.json。

冻结答卷补评分准备六组364份：v8同16、原large83、v6完整83、原limited83、limitedv2同83、v7同16。生产score_saved/ProfileScoring的78项测试通过，现有代码默认向Qwen关闭思考。使用本机独立driver经SSH回环连100既有18148网关，单组顺序执行，逐请求和逐题落盘；首个评分错误停止并保留成功项，不发Agent请求、不改原答卷。证据flash-judge-20261126/{protocol,inputs,README}及后续launch-registration。v9尚在同16测试，完成后固定revision导出并按同一协议评分；两原全量终态后补其余既有答卷。

## 2026-11-26｜v9完整Agent同16已启动，紫裙迟到回调已核

本次f8501032迟到回调与既有acceptance／push-receipt一致，紫裙字段与连续引文机制已验，2HTTP／2935Token／0新增视觉；整段正式质量仍待验，不重测。

v9局部部署terminal及push-receipt已完成，first-sixteen/launch确认原run aa3735于北京时间15:00启动。最近保存快照7/16、running、2并发、fatal_error=null，源码5c45b791；完整16尚未结束。新证据v9-large-rerun/launch-observed.json。有效wait82f6430f-f865-4f06-84d9-1b2a509c1614继续等待16检查点，不重复POST或登记；保持HEAD至driver终态，文档待其回调提交。到16固定revision核完整轨迹、字段来源和整段答案，质量与成本分别判断。v6全83取证已完成，以最新RESULTS及acceptance为准；旧b4等待记录已被完成结果取代。

## 2026-11-26｜v6完整83题证据验收，成本降低但质量待补

v6 120cba已83题暂停，22complete／60partial／1model_error，业务3ccfa64a与2并发保持。b4ddfcf3失败因旧34题行号在新快照重排；已按UUID与原revision核原包，保留已完整6题并仅补43题，完整83份content／trace分页read_revision及原11答案SHA通过。原始失败保留，恢复证据priority-83-review/recovery-1，旧34链接仍依赖原目录。

同83原large→v6：真实HTTP2781→1829（-34.23%）、工具3086→2322（-24.76%）、含去重视觉Token105456493→65476129（-37.91%）。本轮只核新增49题1267HTTP，旧562成功receipt保留；全1829唯一原包／200／Flash关思考温0／输出≤4096且跨组无raw复用。三个OutputTruncatedError的HTTP已计入预算但缺usage，从完整问题、时间、缓存Token、422／565上限及length响应唯一补224473Token，原轨迹不改。其实际输入73116／73116／76832却估算130394／130394／130251，输出预算估算和累计历史仍需后续处理。

本地预检1015→459，不能作HTTP；5道旧分组model_error本轮均未同样失败，但Inverness仍7预检、泰餐45，日期地点语义及Porto第三天未解决。两份原包证明单页64组／9187字符／真实1660组，累计历史仍可膨胀。16次复用guard只是记录，旧ACL送达后仍重复读图；3局部否认guard保留具体证据。接受只读取证与成本统计，正式质量／综合降本未接受，Judge待11/30北京00冻结协议补分，待分不记0；不扩大v6。

主线002的v9同16独立任务wake82f6430f-f865-4f06-84d9-1b2a509c1614保持，HEAD须固定5c45b791直到driver完成push校验；本条本机文档暂存待其回调提交，不能因v6历史回调切换主目标。原全量3960ff5e／6c93e821保持，不重挂／POST／部署／取消。证据候选audit/v6-large-rerun/priority-83-review/{RESULTS,acceptance,summary,mechanism-verification}，保护相册／raw／旧分／119high。


## 2026-11-26｜002紫裙引文修复实测通过，接完整Agent同16题

eda9b0d9在119单例已结束并push核SHA，型号Side-Pleat HR Tennis Skirt与£59均引用连续原文；一轮回答一轮核验、2真实HTTP唯一匹配全200、2935Token、0新增视觉，8既有服务PIDticks保持。接受字段和引用机制；答案对£78原价的解释仍为推测，未接受整段正式质量。107业务回归已过，本轮部署助手27测试通过；旧四图和旧4b回调保持，不重复调用。

下一步在100现有独立8300/8880同16题完整Agent复测字段逻辑，保留v8全部16答案SHA、固定revision与原包，只归档997未执行调度。复用SQLite/cache，不在119复制整库；v6及原双基线保持。新v9 audit区分上传、部署和QA实际阶段，当前尚未发新QA；16后暂停，不自动扩大83。Judge仍待11/30北京时间00，质量与005降本分别验收。原v6全83取证wakeb4ddfcf3保持。


## 2026-11-26｜v8同16题验收未通过，002四图发现引文格式与缺证据混淆

v8 0e7e57已逐16UUID核齐并暂停，4 complete／11 partial／1 model_error；16份全部content及trace分页固定revision已验。307真实HTTP（285主模型＋22去重视觉）唯一匹配全200，Token8897974＋两截断HTTP补回151400＝9049374，381工具；65本地预检不计HTTP。原同16为445HTTP／17377243Token，v7为233／3851311（含检索被阻断的提前放弃）；v6旧34可配14题为178→267HTTP／3740651→8278472Token，不能混16。helper SHA20951395保持、审计Agent/Judge0；未接受质量／综合降本，不扩大83。

披萨／NeurIPS／Marseille／猫视频恢复候选发现及实际读图，未落实必要条件仍保留answer_eligible=false、精确统计拒绝；三月下旬真实[03-21,04-01)共43条。Marseille截图地点仍被模型额外当拍摄地，Porto事件日期更新失败、17本地预检及2次277输出截断；Glasgow13／ACL35次本地预检，条件状态闭环与历史仍未完成。v8 audit/review保存RESULTS／acceptance／机制与唯一raw，callback831e已reconciled。

119需求002四图已结束，11HTTP含1视觉全部唯一原包核验200、15882Token，8保护服务PIDticks保持；d8e084e9已push，可继续提交新代码。NeurIPS／蚂蚁／披萨复用既有OCR得到所需字段，紫裙答案正确读到型号£59但引文改写／省略号导致字段ambiguous，补看后仍引用不规范，不能报4例全通过。已将引用格式错误与缺字段分开：空白差异匹配回实际连续原文，省略改写仍拒绝；现有两次字段核验允许相同答案修引用，不因引用错误要求额外看图。107相关回归／Ruff／compile／domain mypy通过。下一步仅新目录复测紫裙，不重算三成功；原4b回调已提前reviewed，不重放旧driver。此固定候选小测不含检索／完整Agent，正式质量仍待后续验收。

v6全83补采wakeb4ddfcf3保持，原全量3960ff5e／6c93e821及v8已到16，均不POST重挂。Judge周额度11/30北京时间00前不试不换协议；原相册／raw／旧分保持。

## 2026-11-26｜v6完整83题检查点已核，新增49题只读取证

回调5c7153b5及精确job日志已核；联网确认原120cba的83个指定UUID全部到达终态，22 complete／60 partial／1 failed，dispatch_paused=true、worker_alive=true、fatal_error=null。control仍2并发／pause_after_completed=83，冻结业务3ccfa64a，1013整体尚未完成；不扩大、不重发QA、不部署。callback-5c7153b5-reconciled.json保存接续依据。

独立priority-83-review复用旧large-priority-83-review/candidate-v6的34题，逐qa_id／revision／本机答案及文件SHA核对后用链接保留；只下载新增49题的content和全部trace分页。原11答SHA须保持，新增HTTP后续用既有只读精确helper核验，旧562成功原包不重验。完整83成本和5旧分组／局部否认等诊断待新采集；状态标签不作质量验收，Judge仍待11/30北京时间00恢复。

需求002仍为主线，119四图wake4b1b4e48保持；该driver须push并断言HEAD=d8e084e9，因此本条与前条本机文档改动暂存，待其结束统一提交。两个原1013及v8独立监控保持，不重挂。

## 2026-11-26｜需求002字段逻辑实现，119可并行固定素材小测

字段取证/引文/原图来源与回答核验已接生产链路；工具成功不代表字段已确认，OCR足够直接复用，缺失/冲突一次定向补看后可复核，未落实条件和不确定观察保缺口。新增模型检查仍在共享预算。相关290测试/Ruff通过，3叶模块mypy通过，run_turn原2历史类型错误保持，已在119独立源码目录逐344文件SHA／compile验收，正式质量待核。

119实际地址192.168.1.119经100可达（0网段不可达），实时可用约46GiB内存/66GiB盘，内存压力0；可以独立并行。先四张已选候选按100冻结原图SHA验119素材，独立源码使用生产客户端做固定候选字段小测，复用100八槽网关，不复制库/改high/Agent旧run/Judge。此小测不含检索，正式质量与16题收益待完整Agent对照。新证据候选audit/requirement-002-fields。四既有wake3960ff5e/6c93e821/5c7153b5/831e3867保持，不重挂。 新119四图wake4b1b4e48-423a-43d9-bcc5-522a018120a4已注册，输入ab64d2bc／源码d8e084e9；119缺冻结文件名，仅拷四图至独立media并核SHA，0复制DB。driver完成后push核SHA，勿提前更改HEAD令其验收误判；本条文档暂存待回调统一提交。

## 2026-11-26｜旧gzip本机转存已验收，四路只读监控接续

四份2718656033字节gzip均已在本机压缩SHA及解压9497915392原始字节完整SHA／size核验；远端仅释放这四份冗余压缩副本，原.archive.json及新增.offload.json保留完整恢复路径。回调后再核本机四压缩SHA／size和远端四offload回执，home约4.42GiB、10保护PIDticks保持，活动DB／答卷／raw未动，未重启QA。ops ded3bdcd及交接493a9269已push核SHA。

转存wait1a9dba00已验收；四旧磁盘告警wait均reconciled不重放。恢复前真实快照原limited471／large151全1013，v677／83、v8 9／16，四组running／worker_alive且fatal_error=null，版本30c／30c／3cc／c4保持、并发4／4／2／2。以新独立output恢复四路只读attach：原两组terminal、v6 priority83、v8 target16；不得POST／部署／取消／复制DB。新wait按storage-offload-20261126/monitor-recovery-registration.json为准。

v6和v8到检查点先逐UUID／固定revision完整取证、按相同题对照实际HTTP／视觉Token与事实，不能据状态或相似答案验质量，不自动扩大。Judge仍待11/30北京时间00恢复，0有效分不重试。

## 2026-11-26｜四路观察器低盘告警，旧gzip备份转存本机保留全部内容

22da8147与3d304eca／286c0dcb／c414a9d9均同次home低2GiB终止观察，未停止worker。最新只读核原limited466／large147题、v677／83、新v8 7／16，四组running／worker_alive／fatal_error=null。v8 c4bd7f72已完成独立8300／8880验收及push，实际run尾0e7e57，旧v7十六答SHA与18表／10保护PID保持；不能因观察器告警重发QA。

空间增长主要来自活动实验数据库及轨迹；原gzip已归档不重压缩、最终快照不重搬。四份旧建库gzip共2718656033字节转存本机产品项目archives/20261126-flash-recovery-backups，每份压缩SHA及解压完整SHA／size验证后，远端独立helper才释放冗余副本，保留原.archive.json和新增.offload.json恢复路径。第一份已完成本机全验证，后3份和远端释放异步接续。活动DB／raw／答卷均不处理。

运维ded3bdcd本机3测试／Ruff／compile通过，远端ops-offload-ded3bdcd两helper逐SHA／compile通过；真实验收后push。当前回调及四旧wait已在storage-offload-20261126标reconciled。转存完成应核terminal／acceptance／保护PID及余量，再按真实状态恢复两原全量／v6到83／v8到16的只读attach新目录监控；若已到检查点直接固定revision取证，不重复监控或POST。

## 2026-11-26｜v8候选发现修复源码已同步，接独立同16复测

v7全部16题已完成并固定revision取证，质量不接受；较少请求包含首次搜索被阻断后的提前放弃。业务修复c4bd7f72让普通搜索执行已定条件并显式保留待核条件，精确统计继续校验；首次无效补证不覆盖旧条件，候选可继续发现。251业务／26部署监控回归、Ruff／compile及3模块mypy通过。

源码包563文件SHA及compile已远端验收，旧4c823eac源码558文件及10保护PIDticks保持；fcc132仍16答暂停、无活动turn，home约2.13GiB。v8仅独立8300／8880同16复测，复用SQLite／缓存／冻结媒体，不动原v6或两基线、不扩大83。运维先确认空闲归档旧run的997未执行调度并逐题验16答案SHA，再局部切服务、核18表／10PID／版本预算，验收后push并仅一次QA。

执行及新wake记录在产品audit/20261126-flash-agent-candidates/v8-large-rerun；started／deployment／first-sixteen区分实际阶段。当前源码上传完成，尚无新QA launch；后续以回执为准，失败只续失败阶段。Judge仍待11/30北京时间00:00周额度恢复，正式分待补。

## 2026-11-26｜v7首16实测未接受质量，修正候选发现的条件阻断

独立fcc132已16答暂停，全部逐qa_id／revision取证；233HTTP原包唯一匹配且全200，Token3851311与预算相符。原同16为445HTTP／17377243Token；可配对v6同14为178→176HTTP／3740651→2035564Token。成本不能据此验收：披萨／NeurIPS／Marseille／猫视频实际被语义条件或首次无效补证／身份数据阻断，尚未正常取证。三月下旬真实筛选已收敛43条；Porto日期算错、蜂蜜33搜／9本地预检仍保留问题，正式Judge仍待周额度恢复。未扩大83。

据实修复：普通搜索先执行已定筛选，未解析内容与必要身份显式保留且不作满足证据；精确统计继续严格校验。补证原子校验，失败不覆盖条件；候选搜索仍可发现材料。首次检索无需exploration开关或补证引用，Planner区分内容与事件依赖。251项业务／26项部署监控回归通过，Ruff及3模块mypy通过。下一轮仅独立8300／8880同16复测，保留v7十六答原包及SHA，旧run只归档997未执行调度，不动v6和原基线。b80回调已reconciled，不重放旧prepare／QA；报告与回执见候选audit/v7-large-rerun/parallel-run/review。

## 2026-11-26｜v7独立部署验收完成，首16题实跑中

缓存恢复通过：独立tmpfs从6989保存向量构建，0新embedding；18表及保护进程验收通过，7993081e已push核SHA。新版业务4c823eac已在8300／8880单次启动run尾fcc132，最新已答7／16，2并发、worker_alive=true、fatal_error=null；16后暂停核完整轨迹和同题成本／事实，当前尚无质量验收结论。原v6为72／83，原limited429／1013、large136／1013继续，版本及调度保持。证据parallel-run/{live-status,first-sixteen/launch}.json和recovery-1/{verification,push-receipt,prepare-terminal}.json，wakeb80a316e保持，不重复POST／监控。

## 2026-11-26｜独立并行测试停在缓存路径冲突，按阶段续接

恢复已先登记wake b80a316e-3bbc-4ecc-9416-29a2c3163d91，driver已从已验clone阶段启动。新缓存／服务验收后自动push核7993081e，再单次发QA至16暂停；当前登记不等于答题已启动，真实launch见上级first-sixteen。

新实例SQLite副本已完成，18表指纹与13356素材路径通过；旧运维helper仍使用v6固定tmpfs缓存名，因此在cache.mkdir退出，8300／8880尚未启、QA0，旧缓存未改。保留c92d2bc0日志与prepare.stderr，不重放prepare或复制DB。

运维修复把缓存名绑定实例BASE，分离缓存构建阶段；resume-after-clone先只读复核现有副本、源码及保护PID，再续建专属缓存与后续服务。16项部署／监控回归及Ruff通过。业务仍4c823eac，原v6和双基线保持；独立恢复目录parallel-run/recovery-1保留验证及后续新wake回执，不能把部署登记当QA已启动。

## 2026-11-26｜改为独立实例并行验证查询修复

用户明确可在其他服务器并行测试，因此不再等待同实例v6至83才启动新版。通过100跳板只读核119（asus，原153信任密钥）：磁盘67GiB，可用内存仅2.7GiB、交换用满；原high建库与本地模型均保持。100可用内存68GiB，独立新建flash-query-v7-parallel-20261126，产品8300／测评8880，复用同冻结只读素材与18148网关，单独可写SQLite／缓存／配置／答卷。为实现隔离仅新增一份必要的SQLite副本，不复制媒体／不重建相册／不发嵌入请求；部署前校验磁盘预算和18表指纹。

业务4c823eac已独立release逐558文件SHA／编译验收，工具说明四旧失败对齐也包含。prepare_parallel及watch_parallel为局部运维脚本，本机14相关回归／Ruff／格式通过。原v6最近67／83仍继续，既有监控286c0dcb保持；新版另一次QA首16后暂停，按真实条件执行／证据和开销验收后才续83。新实例不替换原candidate或baseline服务，不取消旧run。准备阶段与单次QA回执以parallel-run下文件为准，正式质量仍待冻结Judge。

## 2026-11-26｜四项旧工具返回测试已对齐并通过

逐项核实四项失败源自2026-11-12起的首批返回精简与场景去重，测试仍要求旧字段。首批total／query／can_inspect不恢复到模型输入：内部记录保留候选总数／查询词／页状态，模型根据preview识别可读候选；合影汇总仍由程序计算。scene_hint已完整包含于evidence_summary时省略，摘要截断未包含时仍独立保留。更新测试核字段边界、资产ID不外泄、合影汇总、空候选，以及短／长摘要均保留场景；工具说明明确可选场景字段和首批控制字段省略，运行逻辑未改。

完整toolbox集87通过，查询条件／身份／历史／回合及工具策略等相关集369通过、0失败；Ruff／格式／diff检查通过。保留原validation-final.log／validation.json历史，补充toolbox-contract-resolution.json及独立日志，不混作真实模型答题效果。未发新QA／切服务／改活动run；e739d9ed已上传源码尚未包含本次工具说明，后续部署前须将新提交同步独立候选目录并核SHA。原16→83验收路径保持。

## 2026-11-26｜查询条件、身份与重复历史合并修复进入验证

用户批准实施，并取消四组细分消融；以005减少无效开销、002正确读取和使用证据为主线，一版合并候选先16再83。用户随后要求减少统计翻页，已移除统计offset／next_offset；完整分组超过64组或16000字符时明确返回query_too_broad及数据库总数／组数，保留原始聚合，不让模型翻页拼答案。

已接通Planner共用条件schema、需求ID引用、Agent凭当前回合有效素材引用补pending条件，以及搜索／统计统一执行反馈；明确区分时间／地点／人物角色、来源、媒体和统计单位。未知必要条件拒绝精确统计，探索及其翻页不能销账为满足需求，查询失败不声称条件已执行。支持完整日期范围／下旬和严格失败；时间交集保留时区，跨日历冲突显式返回。身份目录保留姓名／昵称／我锚点／多段关系，缓存同表达，区分无身份数据／缺自我锚点／无关系数据／未命中；拍摄者当前无索引，实际字段覆盖待远端只读验收。重复证据只给模型一份全文，引用原文受压缩保护，新证据保留，无新增摘要模型。

本机相关集469通过、4个原toolbox失败，召回／条件／策略117通过；新涉及8模块mypy通过，run_turn仅原2项类型错误；Ruff／格式通过。源码尚未部署，v6真实GET为56／83、running／无fatal_error，2并发继续，服务仍3ccfa64a。准备独立release、只读数据能力验收和16题payload，先收齐v6固定revision83并核空闲／答卷SHA，再部署，不热切。首16后按真实证据决定续83；冻结Judge仍待11/30恢复，未评分不当0。

证据：产品audit/20261126-flash-agent-candidates/v7-large-rerun、代码docs/refactor/2026-11-26-query-condition-execution-plan.md。现有3d304eca／22da8147／286c0dcb三监控保持，无新POST／部署／取消。

## 2026-11-26｜3343次原包核验通过，同图提醒送达已证但未证明收敛

c672d3a8的44项未匹配均为既有运行中事实核查：21个faithfulness_judge、23个claim_verifier把完整问题嵌入固定“用户问题：…”格式，原helper只核独立消息。0d39bdd3按保存call_type核完整问题及对应固定后续段落，继续保留usage／缓存／时间／工具ID与raw唯一性检查。5本机测试／Ruff／格式／compile及独立ops-http-prompts-0d39bdd3的SHA20951395／compile通过；原上轮耗时2.1秒，本轮在独立http-recovery-3前台有界执行成功，无新wake或模型调用。

原large83的2781＋v6当时34题562全部一raw一call精确匹配，跨组0复用；3343次均HTTP200、实际Flash关思考／温0／输出上限≤4096，原包usage与105456493／16741902含去重视觉Token逐组完全一致。117题固定revision及原8／原11答案SHA保持，acceptance仅接受只读取证；21项原large失败及1015本地预检按原因保留，不能据HTTP200判断答对。根summary／acceptance／RESULTS已更新，旧三轮失败和原包保持，c672回调reconciled。

ACL暴雨题38份精确非视觉原包下载核SHA：同一条复用提醒确实随工具消息进入后续13次请求；送达后仍一次inspect既读图，新增海报论文名而无组织者，不能宣称收敛。更正前交接3／3次inspect的说法：两资产各2次inspect，另分别1／2次OCR；旧表混列工具类型。证据visual-reuse-verification/verification.json。5旧group仅March／Porto在此v6子集，0本地预检但语义未解；条件补证为原large15题152人物未解、v6一题4次，以及13／4次非空过滤未落实，已补query-condition-review/large83-v6-raw-verified-followup.json。

最新既有监控快照（UTC02:30）原limited338／原large97／v642题，均running／无fatal_error、4／4／2并发，业务30c／30c／3cc保持。原全量wake3d304eca／22da8147、v6到83暂停286c0dcb保持，不重复POST／采集／监控；v6尚未全83，不扩大。正式质量仍待11/30北京时间00:00豆包周额度恢复，0有效分不重试／换协议，待分不作0。查询条件及PhotoBench身份方案尚未实现部署；11/27北京15统计17汇报。验收与报告见双基线audit/large-priority-83-review/。

## 2026-11-26｜相同缓存并发响应用轨迹工具ID区分，恢复第二次原包核验

c0acf2ca在原large阶段因第一步Agent的两个并发原包冲突失败，候选核验尚未启动、两组无整组成功receipt。两响应输入／Token／缓存2048一致，保存工具轨迹精确对应large的两个tool_call_id，因此不按耗时猜测或任意选包。helper c8ff439b增加可选完整响应工具ID约束；原large2503／v6的482次工具响应都有完整保存ID，工具名多重集与模型记录一致，配置来源SHA已存。原缓存／问题／时间／usage与一包一次约束保持。

本机3测试／Ruff／format／compile通过，代码先提交后传独立ops-http-toolids-c8ff439b，SHA7930e326／远端compile通过；真实冲突仅选large91544cd3、排limiteda9001c69，Agent/Judge0。远端验收后已push业务审计helper提交c8ff439ba3c3080949b5f3375fc71f87afbae34a，未修改运行release或调度。新wake c672d3a8-654b-42cb-8404-13e0d44eab47已先登记后启动，独立目录large-priority-83-review/http-recovery-2继续2781＋562次原包核验；不能据小验收宣布整组通过。旧http-recovery-1与失败原包／日志保持，c0回调已reconciled。

原三路实验监控3d304eca／22da8147／286c0dcb保持，不重复QA／采集。刚核home7.4GiB／root2.6GiB，归档与快照不重做。查询条件与PhotoBench身份改造仍为设计未实现；Judge周额度11/30北京时间00恢复前不重试，正式质量待补。整组成功后更新summary／acceptance／RESULTS，并核同图提醒的实际传递与后续重复取证、补条件转换病灶。证据http-recovery-2/{helper-deployment,collision-acceptance,tool-id-provenance,launch-registration}.json。

## 2026-11-26｜原包核验并发冲突已定位，仅恢复只读核验

HTTP核验wait1d0ab285在baseline-large阶段遇到extra archive matches退出，尚无整组成功receipt，候选核验未开始；原失败stdout/stderr及joblog保持。两原基线几乎同时发相同问题的Planner，输入SHA／1057输入132输出Token及时间窗一致，但large缓存Token0、limited1024，原helper少了这条可核对约束。只读helper0515ca76增加已记录cached_tokens匹配，保留歧义和唯一raw检查；2本机测试/Ruff/format/compile通过，独立ops目录SHA69ae2f2e及远端compile通过。真实冲突原包验收仅匹配large 4b5301e0、排除limited 9e91f86b，0模型请求；未修改活动release／调度。

新核验目录large-priority-83-review/http-recovery-1，全部2781＋562调用补已有cache观测，新wake c0acf2ca-4a1f-40ce-bba8-0070fa900610继续失败／未开始阶段；原采集、答案、预算统计保持。全量原包审核仍待回调，未宣布质量／整体收益通过。原三路实验监控3d304eca／22da8147／286c0dcb保持，Judge周额度前不重试。证据http-failure-review.json、matcher-collision-review/collision.json和http-recovery-1/{helper-deployment,collision-acceptance,launch-registration}.json。查询条件与PhotoBench身份方案仍未实现部署。

## 2026-11-26｜人物条件方案补充，原large83固定版本取证完成

用户明确保留PhotoBench身份／人脸能力：ATM本轮缺身份题不能决定产品关闭路径。已补查询条件方案：Planner同调用理解人物角色、身份必要性和关系路径，后端按姓名／昵称／有效自我锚点与关系定位实体，Agent补证；明确拍摄者、出镜者、作者与叙述者不同。系统已有已确认姓名／别名及家庭关系数据，但助手先查姓名再富化关系，尚缺关系锚点解析；当前“我拍的”被叙述正则涵盖，须保留明确拍摄者条件。captured_by数据与覆盖待核，不能用出镜关联替代。

能力状态区分无此类数据／表达未命中／歧义／暂不可用及覆盖不足；同条件无新信息不重复解析，有新信息可恢复。关键身份不能静默删除；非关键身份不阻断活动／内容证据。普通模式按真实能力选择入口，all_tools模式保留工具并反馈不可用原因，匿名人脸／人数等仍可用能力不随姓名目录缺失关闭。补独立PhotoBench身份回归，覆盖“明明昵称＋我妈妈关系”“妈妈拍的明明”等；不按题库名称做业务开关。方案文件docs/refactor/2026-11-26-query-condition-plan.md已更新，当前没有业务实现／部署。

原large83和v6当时34题共117份item／全部content及trace固定revision采集成功，qa_id及原large8答／v6原11答SHA保持。原大预算83共享预算2781次，已记录HTTP2779；另2次墙钟末尾HTTP已在网关找到完整问题唯一匹配原包，HTTP200／Token149724已单列补计。全83有18自然回答、40带缺口回答、4模型预算终止、12timeout、9model_error；1015本地预检不算HTTP，终态不等于答对。当前含去重视觉与补回调用Token105456493、工具3086；还需全原包精确验收。

同34题原large→v6：HTTP986→562、工具1044→742、含视觉Token36420775→16741902；这是当前完成子集，非全83／正式质量收益。v6同图提醒1次已触发，仍有重复inspect，需核原包里的提醒及后续行为；5旧分组失败仅March／Porto两题已进入该子集，均无本地预检，语义尚待验。原large15题152次人物无法解析、v6一题4次；精确统计未落实条件原large13调用／v6四调用保留诊断。

取证wait0c3798db已处理，后续只读原包核验新wake 1d0ab285-0d16-4080-9721-e0cf959fd5a5，预期2781＋562次，复用既有远端helper，不发Agent／Judge。有效全量limited3d304eca／large22da8147与v6到83暂停286c0dcb保持，不重挂或改调度。Judge11/30 00:00东八区恢复后按冻结协议补分，全部正式分待补；11/27 15统计17汇报。证据双基线audit/large-priority-83-review/{summary,paired-metrics,mechanism-followups,http-verification-launch-registration}.json。

## 2026-11-26｜原大预算83检查点已到，接续全量监控与固定版本取证

原large f6ebb1已到83优先UUID检查点，回调时87答，后续只读监控快照89/1013答、4并发、running且无fatal_error；产品8297/PID1955696、测评8877/PID1941357仍监听，业务30c67e74保持。原run继续全1013，新增全量终态/异常wake 22da8147-5805-4ebc-a6b3-7428b81d60e4，已核intent/latest，无POST、暂停、部署或重答。旧83 wait4672ab5c已处理，不重挂。

83取证单独登记wake 0c3798db-b71c-4ef3-b22d-b612d97c5676：原large83及v6当时已完成优先子集，逐题固定qa_id/trace_storage.revision并校验所有content/trace分页。采集完成后再核原8/v6原11答案SHA、共享HTTP/内部视觉Token、预算分因及同题配对，并精确匹配共享网关原包；当前尚未完成该审核，不报告83总体收益或质量通过。limited全量wake3d304eca、v6到83暂停wake286c0dcb保持；Judge周额度至2026-11-30 00:00东八区，正式分待补。查询条件改造仍仅方案，复用Planner理解、Agent补证据、后端统一执行，业务未实现/部署。

证据：双基线audit/large-full-monitor-registration.json、large-priority-83-review/collection-launch-registration.json、callback-4672ab5c-reconciled.json。原相册/所有raw和成功答卷保持；北京时间11/27 15点统计、17点汇报。

## 2026-11-26｜查询条件全链路诊断与改造计划

用户明确要求优先解决自然语言到查询条件，范围含地点、人物、媒体和来源，也包含“最近一次旅行／第三天”等事件依赖。核原limited83、候选v2 limited83，以及当前v6即时27题，合计193份回合（题目有重叠），未按参考答案设计策略。v6逐题固定revision、核qa_id及content分页read_revision，只读GET，Agent/Judge请求0，原run继续2并发至83暂停。

确认时间格式／区间未落实；地点只在有人脸组时传入搜索，place又混合GPS／酒店所在地／航班路线；喂猫视频用户和猫仍误作人脸姓名4次拒绝；Porto第三天、Glasgow最近旅行缺可执行依赖；商品数量和事件时间被错用资产统计。原基线／v2／v6分别6题8调用、4题4调用、2题4调用在统计返回ok时未落实非空请求条件。该计数是链路症状，不是答错率；地点统计零结果的行政数据／别名根因仍待核。

推荐复用现有Planner模型调用，加入从工具注册表生成的能力说明并输出共用类型条件；Agent引用所属需求、按证据补全事件锚点，后端统一转换到搜索／SQL并反馈实际和未执行条件。区分拍摄地与正文／目的地、拍摄时间与事件时间；必要条件未知时允许明确标识的探索，精确统计不得静默放宽。保留现有分页，优先修上游。阶段为真实病灶契约→共同执行→Planner/Agent贯通→独立小批及83题验收；原活动版本不热更。当前只完成方案，没有新业务实现、部署或QA。

完整方案：/Users/jzousz/.codex/worktrees/flash-agent-candidates/sentrix-local1171-resume-20261031/docs/refactor/2026-11-26-query-condition-plan.md。证据：候选audit/query-condition-review/{README.md,trace-condition-index.json,source-manifest.json,current-v6/receipt.json}；193组planner/tools来源SHA已固定。当前有效三路wake仍按storage-recovery-20261126/monitor-recovery-registration.json，不重复登记。Judge周额度保持待恢复，正式质量未接受。



## 2026-11-26｜磁盘恢复验收完成，三路只读监控已接续

四份已退休的建库恢复备份由9497915392字节无损归档为2718656033字节，逐份解压完整SHA/字节数与原件一致，压缩文件SHA再核一致，释放6.31GiB；/home可用8.26GiB。原备份内容完整保留于各自.db.gz及.db.archive.json，恢复时解压至新文件并核source_sha256后恢复原路径。活动DB、最终快照、答卷/raw保持；没有QA POST、服务切换或重启。归档工具8c63930a已真实远端验收，证据候选audit/storage-recovery-20261126/acceptance.json。

原limited ea4413为256答/4并发、原large f6ebb1为71答/4并发，v6 120cba为15答/2并发，均running/无fatal_error；有限v2 f9367d仍83暂停。最近500共享HTTP均200，无模型配置告警。先注册新wake并验证初始intent/latest：limited全1013终态 3d304eca-e85f-4b90-83eb-e0990039ed2e，原large83优先 4672ab5c-a030-4a35-a9dc-5eab43414ba4，v6到83暂停 286c0dcb-2932-48de-9b47-c5fb07b19d29。三者仅观察，未修改调度或模型配置；有效表见storage-recovery-20261126/monitor-recovery-registration.json。旧fb1b011f/a375e19f/eb57d4cd及归档b2cf52da均提前验处理，迟到只读reconciled，不重复归档/挂监控/发QA。主分仍待11/30豆包周额度恢复，11/27 15统计17汇报。

## 2026-11-26｜v6只读监控触发磁盘告警，旧恢复备份开始无损归档

v6到83监控eb57d4cd在15答时因/home可用空间低2GiB终止；真实worker正常、无fatal_error，原limited/large基线252/69答各4并发继续，有限v2为83答暂停。未POST、部署、取消或重做答卷。已找到四份旧建库恢复数据库合计约9.5GB，lsof核无打开、WAL空；抽样压缩比约22%。仅将这些已退休备份归档gzip，逐份解压全量SHA/size一致后释放未压缩副本，receipt保留原校验与恢复方法。活动数据库、最终相册快照、raw及答卷保持。

归档工具8c63930a本机2测试/Ruff/format通过，已传独立ops-storage-8c63930a并核SHA/compile；独立wake b2cf52da-90af-49c2-b543-e1792c7df447先登记后执行，待归档真实验收再push。证据候选audit/storage-recovery-20261126及callback-eb57d4cd-reconciled.json。下一步取远端terminal/receipt和盘余量，按旧wake真实状态恢复只读监控，v6仍同run到83暂停，不自动扩大；失败仅续未完成阶段。Judge周额度11/30前不重试。

## 2026-11-26｜v6十一题已核，同run继续83题诊断

3ccfa64a/120cba同11题固定revision取证，119真实共享HTTP均200，0本地预检；原8对照large：HTTP244→68、工具262→66、含去重视觉Token7369073→568587。紫裙29→1视觉，型号/£59有原OCR与一次原图读取支持；NeurIPS真实OCR含Hall E/15:05–15:25并用于答案，蚂蚁CMB/pubMedQA及披萨asset_5c08513d3cfe保持。鸡翅14轮检索和按月统计真实守2023-02-09上界，明确鸡腿不是所求鸡翅。质量待原协议Judge；本轮无同asset重复inspect、未触发新增同图提醒，不能把单次降幅归因于该提示。Porto仍未解决，March结构化下旬/省略年份区间解析被忽略的新问题保留诊断，模型侧64组分页/total/group_count/next_offset实际保持。

11份成功答卷已逐题核SHA保留，完成验收后仅原子将large-v6/dispatch-control.json的pause_after_completed从11改83，并发2/预算100模型600工具/各reserve2/模型/源相册/原83集合保持；未POST/部署/重启。先注册独立wake eb57d4cd-d9da-4b89-baa0-90fbc726672c，再恢复同run，当前11题运行/未暂停。83后暂停供进一步诊断，不作质量或正式发布接受。原有限v2的83题保持暂停，原双全量和fb1b011f/a375e19f监控继续；40942f40首11已本轮处理，迟到按reconciled读取不重挂。原两AGENTS/T006及audit已更新。证据候选audit/v6-large-rerun/review、priority-83-registration.json、continue-to-83.json。Judge周额度11/30前不重试，11/27 15统计17汇报。

## 2026-11-26｜有限候选v2的83题已验，整体降本未通过

f9367d/11deb1c6全部83优先UUID终态并按2并发/83后暂停，首8答SHA保持；完整固定revision取证及1212真实HTTP原包一一匹配均200。原limited→v2：HTTP1206→1212、工具1292→1452、含去重视觉Token17026623→23643330（+38.9%），5条本地分组上下文失败；自然/带缺口回答26/51不代表质量合格，Judge周额度至11/30、主分待补。v2不扩大/不热更。37题真实普通模型额度收尾，48原包均保留问题和工具历史/仅final_answer、每题最多2次且总20/30内；44返回final，4返回无效工具名保留证据。15题omission_conflict，已确认IP端口/另一航段座位/重复正文/现行政策汇总四类局部缺口误拦，规则尚未改；5分组失败纳后续current候选对照。证据候选audit/v2-limited-rerun/priority-83-review/RESULTS.md，callback-ee8e06d1已处理不重挂。

只读审计helper401ec855本机2测试/Ruff/compile→独立ops目录SHA/compile→真实1212HTTP验收，未改运行release或发模型请求。48收尾raw本机SHA保持，其余完整raw保留共享网关。原limited全量232/4、原large66/4、v6同11题11/2均继续，既有wake fb1b011f/a375e19f/40942f40保持。源相册/119high/Oracle/原保护PID/主树四用户改动保持。

## 2026-11-26｜v6发布验收通过，同11题复测已启动

业务3ccfa64a仅切large8299/8879，522源码SHA/compile、18记忆表/9保护PID/v5十一答SHA保持；只取消v5余1002未执行调度。远端真实验收→push核SHA后一次启动run 20261126-075533-2026.11.17-atm-sources-addresses-big_model-120cba，独立wake 40942f40-a297-45a6-a2a6-d065fb4b0d8b，2并发/100模型600工具各reserve2/同11题后暂停，其余思考/上下文/输出/时限/83UUID和1013题库/native_v2协议保持。此次仅修证据签名与一次同图复用提醒，未加看图限次；收益待新轨迹，不自动扩大。

核验时原limited216/原large66各4并发，有限v2为76/2，均保持原wake；新v62答/running。原v5十一答已固定revision和234原包，不接受质量/不扩大；97eaead8已处理不重挂。Judge周额度至11/30 00:00东八区，0有效分不重试，周五报告正式分待补。源相册/Oracle/119high/主树四用户改动保持，见候选audit/v6-large-rerun及T006。

## 2026-11-26｜v5十一题已核，下一版只验证同图证据复用

97eaead8已验11答暂停，固定revision与234真实HTTP原包均200/Flash关思考。原8共享HTTP244→164、工具262→168、记录Token737万→331万；NeurIPS/Glasgow不再unresolved_person并读正文，但NeurIPS缺房间、鸡翅菜品证据不足，不接受质量、不扩大。紫裙29次视觉、Porto20次上下文压缩，现有进展签名把回显问题/编号误算新证据。披萨本轮确实读正确餐桌asset_5c08513d3cfe；鸡翅16轮search上界与所有预览日期实际遵守2023-02-09。Judge周额度恢复11/30，0分有效，不重试。

v6本机仅规范证据签名，并对同原图重复inspect提醒一次按原问题复用字段；新观察/新图继续，无新看图限次，不改FinalGuard/历史压缩。85回合+17预算+28部署评分监控通过、Ruff/format/compile通过；mypy原2项history类型错误shadow-file对照保持。准备只切已暂停large同11题；原两全量/有限v2继续，旧11答与18表/9保护PID保留。当前未新部署/QA，后续本机提交→同步SHA→远端验收→push，长任务先wake。证据候选audit/v5-large-rerun/review及v6-large-rerun。

## 2026-11-26｜独立Judge周额度阻塞已核，答题实验继续

55a1c315已核处理：首题atm-12fc8be9的6次HTTP均429 / AccountQuotaExceeded，明确weekly usage quota，恢复时间2026-11-30 00:00东八区；周五11/27 17:00前不自然恢复。有效分0，余18题未送评，原large评分未启动；独立score_saved已退出，19份输入/冻结协议/失败状态SHA本机与100一致。原失败请求、terminal保留，launch-registration已标blocked_provider_weekly_quota，原run写入0/Agent0。不重复Judge、不降低Flash并发、不换协议混分，周五报告正式分待补。生产JudgeRunner对额度错误重试6次且诊断HTTP状态为null/service_error，此回调只记录，未改活动业务。恢复后核input/protocol SHA，用--resume仅补missing；当前无新重试wake。

只读核验原limited178/1013、原large58/1013各4并发，有限v2为54/2，新large v5为1/2，均running/fatal_error=null。原fb1b011f/a375e19f/ee8e06d1及v5 97eaead8四个wake保持，v5同11题后暂停验收，不重复POST/部署。/home可用约2.9GiB、根盘2.5GiB，快照不再迁移。证据产品audit/20261126-flash-agent-candidates/frozen-answer-scoring/{quota-block-review.json,README.md}及callback-55a1c315-reconciled.json。

## 2026-11-26｜v5发布验收通过，11题复测与冻结答卷评分并行

业务871fbef4仅切large8299/8879，522源码包SHA/compile、18表/9保护PID/v4十一答SHA保持；只取消v4余1002未执行调度。远端真实验收→push核SHA后一次启动新run 20261126-070857-2026.11.17-atm-sources-addresses-big_model-e0beaf，wake 97eaead8-01a4-434c-a489-bace0e2179e0；2并发/100模型600工具各reserve2/同11题后暂停，思考/预算/83及1013题库/原native_v2协议保持。只收窄人脸强筛至照片/画面/身份证据，非照片主体不再触发；质量待新实测，不自动扩大。

独立冻结评分已登记wake 55a1c315-6334-43e4-a983-d865b0c34485，先v4十一答+原large八答，共19；source qa_snapshot真实完整1013行/定义SHA核验，19原答案与runtime_turn一致，输入/协议/评分代码SHA已远端核，生产ProfileScoring/冻结协议、无GT图片。原run不写/Agent0；原API运行中禁止补评，因此采用独立导出评分。score_saved首Judge错误即停，成功项续评不重算，失败原包保留；本批已因周额度失败终止，有效分0，详见上方最新记录。后续全量正式补评分须明确复用/导入办法。

最新原limited174/原large58各4并发继续，有限v2为53/2继续，三个原wake保持；新v5 None答/running。c58f5ea8已验处理不重挂，原v4仅证明降本与参考日链路、未接受质量。源相册/Oracle/119high/原保护服务/主树四改动保持。证据候选audit/v5-large-rerun及frozen-answer-scoring。北京时间11/27 15点统计17点汇报。

## 2026-11-26｜v4十一题取证完成，定向收窄人脸筛选语义

c58f5ea8已验11答暂停，95条真实HTTP逐调用原包均200。原8题244→66请求/262→70工具/737万→64万Token，但NeurIPS仍被structured_fact主体人脸强筛拦住，不接受质量、不扩大。蚂蚁原图/OCR恢复，鸡翅8轮真实检索均应用截至2023-02-09；最终菜品证据仍不足。披萨本次仅预览文字/正确asset交付，没有再次原图回看；Porto本轮无上下文失败。见候选audit/v4-large-rerun/review。

本机v5只把人脸强筛限定到照片/画面/身份需求，结构化、正文、OCR和语音主体不触发；独立照片人物条件保留，125相关业务通过/4旧toolbox失败保持、mypy/Ruff/compile通过。部署与独立答卷评分20测试通过。拟仅切已暂停large同11题复测，原基线/有限v2不热更。新增score_saved复用生产ProfileScoring与冻结native_v2协议，独立导出评分、原run不写、Agent0、失败即停/成功续评不重复；尚未请求Judge。原基线162/58各4并发、有限v2为49/2继续，三原wake保持。下一步本机提交→远端SHA/局部验收push后启动v5与既有答卷评分，长任务先wake。

## 2026-11-26｜v4局部发布验收通过，同11题独立复测接续

业务4bc53cad已仅切large8299/8879，519源码SHA/编译、18记忆表/9保护进程保持、旧v3十一答SHA逐题通过，旧36e9da只取消1002未执行调度。远端真实验收后已push核SHA，未热更原基线/有限v2。新run状态run_created，20261126-064511-2026.11.17-atm-sources-addresses-big_model-f4fd18，独立wake c58f5ea8-7769-4e2f-b128-a6686c6a6149，2并发/100模型600工具/各reserve2、同11题后暂停；思考/上下文/输出/时限/83题库UUID/native_v2延期Judge保持。证据v4-large-rerun/deployment及launch-registration.json。033c4593已验处理不重挂。

当前原limited147、原large57各4并发继续，有限v2诊断45/2并发继续；原三个wake保持。下一检查点固定revision取全轨迹，核文字主体恢复、真实参考日filters及候选日期/统计上界、披萨正确asset与答案证据、原8配对共享HTTP/含内部视觉Token与漏答。v3只证明降本和分组分页链路，质量未通过，Porto长历史循环与局部否认仍待诊断；不自动扩大v4，待Judge不记0。/home不复制库或删raw，源相册/Oracle/119high/主树4原改动保持。

## 2026-11-26｜v3十一题已验，不扩大；定向补文字主体和参考日

033c4593已核11答暂停，固定revision原包与206条真实HTTP逐调用核验通过，均200/Flash关思考。原8题HTTP244→100、工具262→111、记录Token含内部视觉737万→195万，但蚂蚁医疗visible_text主体仍误当人脸，漏答；不算质量通过/不扩大。鸡翅最终日期合题，但检索未生效时间条件，不能凭最终答案报修复完成。分组模型侧64项/9187字符、1660组总量与续页保留；3旧失败均产生回答，Porto仍51本地预检/73真实HTTP，长历史循环待解决。餐桌引用仍读正确asset_5c08513d3cfe/MOVENPICK，地点归属保留不确定。详见v3-large-rerun/review/{RESULTS.md,acceptance.json,paired-metrics.json,http-archive-exact-verification.json}，待Judge不记0。

v4本机仅补图内文字主体/独立人物照片语义，以及显式历史参考日在planner/检索/统计的传递与相交；124业务+17预算+15部署监控通过，4旧toolbox失败保持，Ruff/compile/mypy通过。拟同11题独立复测，仅切已暂停large8299/8879；先核旧十一答SHA、18表/9保护PID，取消1002未执行，不热更原两全量/有限v2。当前未部署/未新QA，见v4-large-rerun。原基线136/53各4并发，有限v2为39/2并发，原wake保持。

## 2026-11-26｜v3真实分页验收通过，11题独立复测接续

业务f60aba02已发布large8299/8879，18表/9保护PID/旧8答保持；只读helper缺SQL时间函数的491bc7eb已处理，不重放部署/取消。helper436e89a0本机回归通过→独立ops目录SHA/compile→真实1660地点组26页逐项还原完整统计，总13356资产，每页最多9854字符，0模型请求/无DB写入；原release文件/服务保持。f60与436已push核SHA，证据v3-large-rerun/validation-recovery-1。

新11题复测状态run_created，run 20261126-054519-2026.11.17-atm-sources-addresses-big_model-36e9da，独立wake 033c4593-a3d5-4cf6-ac5a-4cf4a1d81a9b；2并发/100模型600工具各reserve2，原8+3真实溢出题，11后暂停。payload/control原子更新与SHA保持，完整1013及83UUID集合/思考/时限/Judge协议不变。没有重复旧8成功；本轮独立版本对照。原两全量102/38各4并发、有限v2诊断16/2并发继续，原三个wake保持。到11先锁revision取证/事实核验/配对共享HTTP+含内部视觉Token，不自动扩大、不提前报质量通过；Judge待补。见qa-launch-registration.json及first-eleven。

## 2026-11-26｜v3候选已发布，验收脚本函数缺失已本机修复

491bc7eb失败已核：large8299/8879实际已切f60aba02，517文件/18表/9保护PID及旧8答SHA通过，旧v2仅8答取消1005未执行；新QA0。失败来自独立只读verify_group_pages连接未注册生产SQLite capture_sort_key，业务连接本来已注册。源release不修改/服务不再切换，修helper沿用生产time_sort_key/_capture_in_bounds，只读UDF与拒写回归1项通过，Ruff通过。提交后仅同步helper到独立ops目录，接续真实1660分组验收→push→原子payload/control→独立wake一次启动11题；不重跑部署/取消。

原两全量最新limited102/large38，各4并发；有限v2到83诊断16/2并发继续。所有原wake保持。证据v3-large-rerun/deployment/{verification,answer-preservation}.json、initial-validation-failure.log及callback-491bc7eb-reconciled.json。此刻11题尚未发，恢复不得误报已跑。

## 2026-11-26｜v3通用时间/分页与最小来源代码完成，准备独立11题

本机修普通活动time条件不再依赖人脸、planner题设参考日按“截至YYYY-MM-DD”保留历史上界，解析器/统计支持同表达；分组模型输出每页64项，真实total/group_count/next_offset保留，不重复value+rows。planner照片文字不再无故追加邮件佐证，明确邮件来源仍保留。FinalGuard局部否认本轮未改。业务312项308通过/4既有失败，部署监控13项通过，Ruff/compile和4模块mypy通过。

冻结v3-large-rerun：原8题+3条真实上下文失败题先11答暂停，83UUID集合及全1013/100模型600工具/2并发/模型思考与Judge协议保持。只切已暂停large8299/8879；原large v2八答及raw保存，取消1005未执行后归档SHA再切。原有限v2到83和两全量不动。提交后同步新release/SHA，远端18表/9保护PID/旧八答及真实1660地点组分页全量一致验收→push→一次QA，长任务先wake。当前未发布/未发新QA，证据v3-large-rerun。

## 2026-11-26｜大预算v2八题已验，下一版修通用时间与上下文缺陷

大预算e9700d八答暂停已核，HTTP244→125→124，工具262→143→155，记录Token含内部视觉7369073→3632890→2658275；主分待Judge。正文主体漏答恢复、餐桌引用保持正确，但鸡翅回答2024年而题设截至2023-02-09，本版不扩大。证据产品audit/20261126-flash-agent-candidates/v2-large-rerun/review及callback-993ff352-reconciled.json。普通额度收尾这8题均未触发，不能报真实验证。

已确认scope.time仅有人脸组才传入检索、planner遗漏题设参考日期；另原limited83三题地点分组1660项重复输出导致本地上下文溢出。下一版本机修时间筛选/截至表达、分组分页与最小来源规划，在候选large独立复测；有限v2继续83诊断，原两全量继续，均不热更。当前无新业务/部署/QA。全量limited wake fb1b011f、large83 a375e19f、候选limited83 ee8e06d1保持。

## 2026-11-26｜有限原基线83已齐，完整取证与全量监控接续

原limited ea4413的83优先UUID已完整取证，回调时全run84答且4并发继续。按最终stop_code，40/83模型额度触发（48.2%）、2/83工具额度触发（2.4%）；14自然回答、26带缺口回答、40预算耗尽、3本地上下文预检失败。共享HTTP1206=1136主模型+70内部视觉，83本地预检不计HTTP；工具准入1292、记录Token17026623，中位题耗时300.3秒，主分全部待Judge。83题终态不可当全正确，3失败答案为系统说明。

新增程序病灶：3条query_memory_facts按place分组结果JSON约22.5万字符，下一提示词约31万Token，超131072本地停止，HTTP未失败。保留原基线并归档context-overflow-diagnosis.json供候选修复；不混成上游故障。取证固定每题trace_storage.revision并验证qa_id/所有分页；初轮运行中index变化造成分页拼接失败的只读原包单列保留，不纳统计。原8题budget/模型元数据/答案与旧报告一致。

证据产品audit/20261126-flash-dual-baseline-launch/limited-priority-83-review/{RESULTS.md,acceptance.json,summary.json,rows.json,baseline/}。11d5f1f1已验处理，全1013终态/异常新wake fb1b011f-e888-4f49-9229-38538012c6bb先行接管；原run业务30c67e74/4并发持续，无POST/热更/重答。监控954de317支持--checkpoint terminal，6本机测试/Ruff/compile通过，仅本机只读ops，不改远端release。large原83监控a375e19f与候选limited83 ee8e06d1、large8 993ff352保持；旧83回调不再重挂。


## 2026-11-26｜有限v2首8复测完成，同run继续83诊断

有限v2 f9367d首8原包已核并与原limited/v1配对：共享模型HTTP91→70→91，工具准入93→62→96，记录Token（含去重内部视觉）831260→473750→1231166。v2恢复蚂蚁医疗/NeurIPS的正文主体取证，鸡翅遵守题设日期；事实与Judge仍待验，紫裙新增尺码及披萨门店亦未核实。整体降本未通过；本8题最多18HTTP，完整历史预算收尾仅测试覆盖、尚未真实触发。证据v2-limited-rerun/review/{RESULTS.md,acceptance.json,paired-metrics.json}。

真实轨迹确认已读照片文字并答后，planner SOURCE_TEXT仍要求邮件/正文补搜；IP的局部端口缺失被FinalGuard当作整体否认，但多数额外检索发生在首答前。尚未修改这两处业务；下一版须保留明确邮件来源约束与真正整体否认保护。按用户授权灵活实测，有限v2原run仅原子将control暂停8改83、并发2保持，原8答案SHA逐题保持，无POST/重启；83后暂停，用于诊断范围与退化，不作质量/降本通过结论。

只读监控0f6a56ab支持candidate端口8878/8879，10项测试/Ruff/compile通过，不改活动release。先登记新wake ee8e06d1-b348-44d6-9cbe-a81490f8f9e4 后继续同run，见v2-limited-rerun/{priority-83-registration.json,continue-to-83.json}。旧e73磁盘告警已处理、替换64799a78首8也已验，后续迟到回调不重放。原基线83监控11d5f1f1/a375e19f及候选large v2首8监控993ff352保持。/home快照迁移已解决，不重复搬迁。原两全量30c67e74、候选11deb1c6均保持，Judge延后，待分不计0。


## 2026-11-26｜双全量83检查点监控恢复，原答题未中断

f4ff2b2c有限组与c9804024大预算组原监控均因迁移前/home低2GiB退出，仅告警、未停止worker；当前磁盘约4.28GB，先前只读快照迁移已经解决，无再次迁移/删除/重发QA。核原run有限ea4413已78题、大预算f6ebb1已31题，running/无fatal_error、各4并发、未暂停；原四服务及三保护PID起始时间保持。共享网关最近500请求均HTTP200、Flash关思考无漂移。有限83优先UUID已有78条已保存，剩5条未到检查点，评分全部延后，不计0。

已保存limited-priority-monitor-recovery/{acceptance,limited-run,large-run,items,request-metadata}.json与两旧wait的reconciled.json，保留旧告警终态。需为两组分别以新目录只读attach原run至83优先题或异常，不发送POST/不改control/不重启；到83再下载轨迹并另挂全1013终态通知。原候选v2两组各2并发复测8题（limited f9367d/wake64799a78、large e9700d/wake993ff352），独立保持；v1已因漏答/题设日期问题不扩大，按新实测继续005/002，不机械等待全1013或强做预算交叉。长期目标降开销/保质量/提高性能和北京时间11/27 17点汇报不变。


## 2026-11-26｜大预算首8验收，v1不扩大，v2副本发布

大预算v1的8题已配对原基线：共享模型HTTP244→125、工具准入262→143；记录Token含内部视觉7,369,073→3,632,890。Wi-Fi98→4；NeurIPS因正文主体被强当人脸名而漏答；鸡翅99→73但Token增加且无视题设2023-02-09，回答2025年，v1不扩大。披萨旧结果集rs_8aebff66d44f/photo_2经多次新检索后仍正确读asset_5c08513d3cfe及MOVENPICK，引用修复实测生效。主分待Judge，成本下降未构成质量验收。证据large-first-eight-review/{RESULTS.md,acceptance.json,paired-metrics.json}。

旧wake d0fe86c7仅迁移前低2GiB告警，当前/home约4.3GB；未重发QA/未重复快照迁移。已有v1八答及raw完整保存，取消余下1005题调度后逐题答案SHA通过。部署脚本133c2d5a支持按组隔离，10测试/Ruff/compile通过；本机提交→100脚本SHA78ef0e9b核验→真实发布验收→push。初次系统Python3.10缺hashlib.file_digest，停在源码校验前、无intent/配置变更/重启；保留空阶段目录为large-v2-preflight-python310-failed后用现有Python3.12运行，未重放取消。

业务11deb1c6仅将大预算8299/8879切为与有限v2一致的修复：正文主体/人脸语义及完整历史预留收尾。511源码SHA、18记忆表、9保护进程ticks及旧8答案保持；100/600、各reserve2、2worker、推理/planner/all_tools及Flash关思考128K4096均保持。原两全量基线和有限v2进程未动。大预算同8题复测payload/control已冻结，83UUID及评分协议不变，先蚂蚁/NeurIPS/鸡翅，8答暂停；登记独立wake后一次启动，不扩大v1。有限v2原wake64799a78保持。题设日期未进入检索的通用缺陷待下一轮轨迹定位，禁止用GT或题号专设策略。


## 2026-11-26｜v2同8题已启动，低盘告警已处置

新v2有限run为20261126-045653-2026.11.17-atm-sources-addresses-big_model-f9367d，实际build11deb1c6、2并发运行，最新1答/无fatal_error；首8后暂停。独立wake e73cc665-4d53-4e88-b73b-83117db2b7a6启动成功后因/home仅1957777408字节触低2GiB告警，监控退出但QA继续；禁止重放POST。已核这不是答题失败，后续只attach原run监控，原始first-eight证据和回调完整保留。

共享/home几乎满，未删除任何结果/raw或搬活库。已将只读最终快照sentrix.db（2439962624字节）迁到另一ext4磁盘/var/tmp/realmagic-flash-snapshots/atm-flash-no-thinking-final-20261126-v1.db，原快照路径为软链接；SHA a82ad2a317eae4e2236bcf17f68c53a4485d5c425024ef81801616e1b314de82前后相同，目标444，source路径不变。/home恢复4407410688字节，根盘3049046016；后续恢复/检查仍用原路径。脚本本机ccc8ae14验证提交→100SHA/compile→真实迁移验收后push；监控新增existing-run只attach不POST，6测试过。证据v2-limited-rerun/{launch-registration,first-eight/terminal,snapshot-relocation,run-after-disk-fix}.json及callback-e73cc665-reconciled.json。

业务仍仅有限候选11deb1c6；原全量、large候选、相册内容/索引、Judge协议均保持。下一步先独立wake attach f9367d到8或异常，输出first-eight-monitor-2，首8配对v1/基线后决定下一版，不能自动扩大或重跑成功。large独立wake d0fe86c7仍按其本组证据处理，不重复登记。


## 2026-11-26｜v2有限副本发布验收，冻结同8题复测

业务11deb1c6仅切候选8298/8878，511源码SHA/远端编译及真实配置已验：20模型/30工具、各2预留、2worker，推理开/planner/all_tools、Flash关思考128K/4096保持。18记忆表与原快照逐列SHA保持，9保护进程ticks保持（含原双全量4服务及候选large2服务）。相关215测试211通过/4旧toolbox失败保持，部署回归2通过；本机分支已push20c42308并核远端。

旧limited v1的8题已归档并逐题按原答案SHA验保持，停止其余调度，run790fec为cancelled。取消任务会补1005未执行占位行，item_count从8变1013但agent_completed仍8；初部署在此断言中止，服务尚未切换。已本机修订脚本20c42308、核远端SHA，显式--continue-archived只接配置阶段，未重放取消/QA。原release7fbb4ed8保持，新增release-11deb1c6，部署证据limited-v2-deployment/verification.json及answer-preservation.json。不得按item_count误报执行1013。

v2-limited-rerun已冻结同8题：先蚂蚁医疗/NeurIPS/鸡翅，再其余5，完整1013题库/83优先UUID不变；原评分协议延后Judge。原payload唯一实验差别为版本与优先顺序/独立control路径；2并发、8答暂停。准备先独立wake再POST，未通过这轮质量验收前不扩大。最新原基线69/29题、候选large8题，均保持原版本/原监控；large d0fe86c7检查点由其独立回调处理，不重挂。


## 2026-11-26｜有限候选首8验收，v1停止扩大并修两项通用缺陷

49ab8050已核first_eight_ready，limited原run790fec完成8题并暂停。配对原limited基线同8题：共享模型HTTP91→70、工具准入93→62；model_calls口径Token822848→468434，尚未归并工具内部视觉Token。Judge待补、并发/排队不同，不能据此宣布质量保持或因果时延收益。蚂蚁医疗因source_text主体被当人脸名而拒答，基线本可回答；NeurIPS也受该拦截。鸡翅无第一人称阻塞后仍在请求额度用尽时丢取证历史，只剩候选数量。披萨跨检索result_set_id+handle已正确读餐桌，但最终将品牌和附近酒店合并为一家，质量未通过。证据产品audit/20261126-flash-agent-candidates/limited-first-eight-review/RESULTS.md及acceptance.json。

v2只修正文主体/人脸过滤语义与完整历史预算收尾：source_text主体和显式email/document检索不做人脸强筛，混合需求中的明确照片人物保留；普通请求额度用完时仅final_answer，最多两次既有预留，严格步数/墙钟/总额照常约束。215相关测试211通过，4原toolbox失败对照保持；Ruff/compile/diff通过。新增有限组局部发布脚本，拟先归档已暂停v1八答并结束剩余调度，确认无活动turn后仅切8298/8878至独立release，再同8题复测。此刻v2未部署/未发QA。large候选及两个全量基线保持，large独立wake d0fe86c7不重挂。不得直接扩大v1。




## 2026-11-26｜候选准备验收与启动目标纠正

候选准备已验收：release7fbb4ed8，18记忆表/各6989缓存与最终快照一致，0新嵌入；真实题库1013/SHA13d07b33及共同ATM native_v2协议匹配。各2并发，20/30和100/600，首8暂停，完整83优先顺序保持。原基线最新limited55/large19均running/4并发，原83监控保持。

首两次启动因payload仍指向原8296/8297，版本/worker数核验中断，QA0/无答卷，失败run尾6ed573/3f1d57及first-eight全部原包保留。已将仅sentrix_url改至候选8298/8299，SHA核后原子落地；watcher48bfe1c7增加发前目标和payload SHA校验，10项部署/监控测试、Ruff/编译通过。本机7保护进程ticks再核保持，原活动基线无重启。失败回调fcde2dbe/08ea0ab5已处理，不重复发POST或重做成功。

纠正后两个独立wake已登记并启动watcher：limited49ab8050-0296-481b-95c3-ba45dfd74ea4、large d0fe86c7-fa75-48a8-b108-d0d816650c00；新证据分别first-eight-v2，纠正后limited run尾790fec、large尾2211ea均model_deploy/scope_setup完成、qa_eval运行中，runtime_snapshot分别指8298/8299；真实回执已保存candidate-relaunch.json。各2并发首8完成暂停，独立wake49ab8050/d0fe86c7保持。旧监控输出不可覆盖。到首8或异常自动续接，告警不停止worker；核8题实际共享HTTP/Token/耗时及完整取证与最终答案，再按原协议补Judge，质量未测前不报收益，不自动扩大。

005查第一人称活动人物条件与重复取证收敛，002查result_set_id+handle到正确asset及实际图片证据使用；4额外多步题查误收尾。/home约2.7GiB，低2GiB告警；候选最低2并发，原基线持续429按4→3→2减新调度，保留在飞和所有成功。源相册/119high/Oracle及主树4份用户改动保持。候选业务及监控修复已push并核远端SHA，见产品审计push-receipt.json；业务运行release7fbb4ed8保持。


## 2026-11-26｜候选代码完成，独立实验准备

候选已本机提交07dd8c94，部署配置整理7fbb4ed8；510源码包已同步100，包SHA/远端编译通过。独立实例准备已由wake2d6ddf14-5b31-44eb-a8ee-086d4f60e4e4启动，终态验收后立即启动两组各2并发优先8题；此刻尚未候选QA。prepare按18表/独立缓存与实际预算验收，失败按阶段续；远端验收后push。实验payload和8题清单已冻结，见本审计目录。

用户已授权按实际病灶灵活并行实施，优先降低开销并保持质量、修正原图引用。独立候选分支 codex/flash-agent-candidates-20261126，原全1013基线30c67e74继续保持。候选含三项：明确第一人称活动不转人脸姓名条件；跨次检索使用result_set_id+asset_handle，保留旧字符串对最新集合的用法；重复取证无新信息时提醒后在完整历史下最多两次收尾，新查询与新证据继续。需求002这版先处理已复现的引用错误，尚未增加强制看图策略。

本机业务回归230项、toolbox42项通过；4项toolbox既有失败与原HEAD对照一致（首页隐藏total/query/can_inspect及scene_hint缺失），单列保留。部署5项通过，Ruff/diff/编译通过。预算质量测试使用真实有新照片的翻页fixture，保留评审耗尽时已写答案。未将旧测试失败归为新增缺陷。

候选独立产品8298/8299、测评8878/8879，各2题并发，20/30和100/600；复用最终快照与原网关18148，从保存6989向量建独立缓存，0新嵌入。两组先冻结全1013题库并优先8题到点暂停：4已知机制题＋4双基线已完成图文多步题，其余83及全量可在同run继续。Judge延后，原包留存；实际效果待配对实测，不能据测试声称质量不降。后续根据结果拆分循环/人物/引用贡献，机械预算交叉不再强制优先。

原4用户改动、原8294/8874/旧网关和119high/Oracle保持。部署后核SHA与实际配额、相册指纹、原保护PID；长任务wake到终态，失败按阶段续，成功不重放。

## 2026-11-26｜005循环与002跨检索引用离线定位

已保存产品audit/20261126-flash-dual-baseline-launch/code-diagnosis/分析与修复方案.md及7项离线复现，相关既有60测试通过、Ruff通过。核心源码与活动30c67e74一致，业务未改/未部署/新模型请求0。

005：鸡翅person="我"被当已确认人物姓名，内容检索前即unresolved_person；换query无效。失败计数在夹入其他工具后归零，无进展只提醒一次；脚本化12步复现提醒后仍9次调用。候选分开修叙述者人物条件和同阻碍重复收敛，保留合理探索。现有应急收尾不带工具证据，不能直接提前套用；需在正常上下文使用原共享预算/收尾预留。质量保持与成本收益待同题评分，不把当前相似答案当质量相等。

002：跨检索photo_N复用，首页隐藏result_set_id，四读取工具强制覆盖成最新集合，交付旧集合列表也不能解除同名歧义，均已复现。候选统一结果集+handle绑定到预览、schema、准入、看图/读字、证据及每项交付，核本turn和scope；修正选图后再核视觉/答案使用。

查询快照limited23/large8，均running/4并发/fatal_error空/待Judge；原83检查点wake f4ff2b2c/c9804024保持，不重复POST或重答。七源码指纹、复现和查询快照见本轮verification/progress，用户四原修改保持。本轮为诊断，候选未实现；后续独立候选验证提交→同步验SHA→远端验收→push，活动全量不热更新。

## 2026-11-26｜大预算首4验收，双基线继续

large尾f6ebb1首4全部有答卷，实际共享模型98/6/8/99（内部视觉2/1/1/0）、工具准入115/5/6/99；2题模型额度触发，0工具总额触发。100决策步/3600秒、100/600及各reserve2、planner先行/9工具all_tools已核。Wi-Fi的140条模型操作为96次成功chat＋44次本地PromptTooLongError预检，加2内部视觉共98次HTTP；44预检全部逐项取证，不计HTTP预算。主统计以request_limits及原包，页面通用计数另列。

只读验收18记忆表与快照一致、三原保护进程保持。551共享网关原包完整且HTTP200；409答题请求全部stop/tool_calls，142健康探测中5条8token length单列。40答题请求的输出额度按既有上下文剩余量缩到4096以内；原核验脚本只接受恰4096而失败，f8fe2c81修正为正数且不超过4096并核metadata一致，本机Ruff/编译→100SHA/编译/真实验收→push均通过。只改独立核验脚本，业务release30c67e74保持，未重启。

large83检查点wake c9804024-689b-46f8-bb41-8cbb4ba51ffd已登记后原子去首4暂停，在同run继续余1009；limited原wait f4ff2b2c-3575-41fe-a143-9c48ad98a557保持。新large精确wait/恢复回执见large-priority-monitor-launch.json，不重发POST/重做4成功题。两组4并发，持续429时4→3→2且保留在飞；home约7.5GiB。待评分不计0，原native_v2协议保留。

已保存首4同题机制对照first-four-paired-mechanisms.json：两题两组都触发模型额度，仅为005机制候选，实际失分待Judge。83轨迹就绪后冻结100/30和20/600交叉子集；002按工具可见/准入/送图/识别/答案使用结合代码定位，首4不足以确认程序故障。保留源相册、.119high、Oracle及用户4原改动。本节取代此前large仍待首4的当前状态。

证据：large-first-four-review/{acceptance,verification,local-preflight-errors}.json及完整分页trace；旧wait65bf0f2a已处理。下一回调按实际worker与成功项核验，不盲重跑。

## 2026-11-26｜有限预算首4题验收，原全量任务继续

limited run尾ea4413首4全部交卷，保持待Judge评分。4个planner均先于Agent执行，冻结9工具all_tools；实际100决策步/3600秒、20模型/30工具、各预留2、共享内部看图已核。4题真实模型尝试18/6/8/19（含内部视觉0/1/1/5），工具准入22/5/6/23；2题stop_code=model_call_limit，0工具总额触发。终止标签step_budget_exhausted不能直接解读为100决策步耗尽。通用model_call_count漏计内部视觉，实验主统计以request_limits与HTTP原包为准，基线业务保持冻结。

只读验收18记忆表与快照规范化指纹相同；277现存共享网关原包完整、均HTTP200，202答题请求stop/tool_calls，无答题截断；75健康探测中2次8token length单列。原三保护PID/启动时钟保持。脚本verify_checkpoint已本机验证提交44fd732c、100编译/SHA/真实执行通过。

4题中至少已复现模型额度机制，是否失分由后补原ATM评分确认。005先保留机制候选，预算触发而回答正确的题不强纳修复集；002继续基于新轨迹取证。large仍由独立首4wait65bf0f2a监控，不重复POST/改其控制。limited只去首4暂停、同run继续余1009，不重做4题。新watch_progress仅观察已有run、逐UUID确认83优先题全部终态，并监控连续429/模型漂移与/home低于2GiB；不停止产品worker。下一精确wake与继续回执见产品audit/20261126-flash-dual-baseline-launch/limited-priority-monitor-launch.json。

证据：limited-first-four-review/{acceptance,verification}.json及4项完整item/预算/planner和可分页trace；旧wake6d7b933f已验处理。用户4份原修改保持，后续代码与监控提交在远端验收后push。


## 2026-11-26｜双基线准备已验收，冻结首4题启动配置

启动回执：{"limited": {"wait_id": "6d7b933f-de9f-4a05-939b-c5906c61c4d2", "status": "qa_started", "payload_sha256": "359a63dd38035d9cc4fa2df53c5f342344a51d29919f99ca943d745700960be1", "launch": {"suite_id": "suite-20261126-025319-6cb384", "run_ids": ["20261126-025319-2026.11.17-atm-sources-addresses-big_model-ea4413"], "album_id": "2026.11.17-atm-sources-addresses", "models": ["big_model"], "qa_set": "atm-bench", "mode": "reuse", "graph_enabled": true, "reasoning": true, "existing_scope_id": "PhotoBench-20261124-221506-2026.11.17-atm-sources-addresses-qwen3.8-flash", "current_model_snapshot": null}}, "large": {"wait_id": "65bf0f2a-b564-4c9c-a251-6d9a25347f39", "status": "qa_started", "payload_sha256": "6836b4174b7afe2b105ed1db5595e3754cbf353e21bd06867f6843d0a4ed7677", "launch": {"suite_id": "suite-20261126-025319-358f1d", "run_ids": ["20261126-025319-2026.11.17-atm-sources-addresses-big_model-f6ebb1"], "album_id": "2026.11.17-atm-sources-addresses", "models": ["big_model"], "qa_set": "atm-bench", "mode": "reuse", "graph_enabled": true, "reasoning": true, "existing_scope_id": "PhotoBench-20261124-221506-2026.11.17-atm-sources-addresses-qwen3.8-flash", "current_model_snapshot": null}}}。运行代码30c67e74、共同代码/监控已push871e34cf。两个独立wake到首4或异常即续接，精确run保存baseline-launch.json；不重放POST。

准备wait a40cff4d已验收：独立8296/8876、8297/8877及18148健康，共同代码30c67e74，实际20模型/30工具和100/600。18记忆表仅规范化素材绝对路径后与最终快照一致，各6989已有向量缓存与检索验收通过，0新增嵌入；原8294/8874/网关PID与启动时钟保持。/home可用约7.6GiB，派生缓存在/dev/shm，重启后需按保存向量重建。

真实manifest确认atm-bench为完整1013题。两个run-payload和首4暂停control已冻结并同步，逐文件SHA一致：reuse原scope、big_model实际Qwen3.8 Flash、reasoning/graph开、4并发、3660秒等待、83优先UUID、defer_scoring=true。评分固定当前ATM native_v2及生产默认提示词/原豆包供应商，非旧Oracle所有提示词逐字复刻；两基线协议完全相同。QA不发Judge，待评分不作0。

首4监控脚本只提交一次POST，保存明确intent/run_id、实际请求元数据和轨迹；到4题暂停或异常即wake，监控不停止产品worker。验收后原子删除pause字段，原run继续，成功题不重做。持续429按4→3→2减新题并发，所有失败保留。部署准备已结束，下一阶段为已授权双基线答题启动；精确wait/run回执见产品audit/20261126-flash-dual-baseline-launch。


## 2026-11-26｜双基线共同代码与独立实例准备

已提交30c67e74并同步100，新独立实例准备单元已启动，wake a40cff4d-7d09-4294-852b-54d3ece38e17 绑定此阶段；终态回调验收后继续授权双基线启动。507源码SHA及脚本SHA同步一致；QA尚未开始。

用户已授权执行。planner共同基线明确两模式先规划、冻结工具名单并记录策略；74回合测试通过。测评延后评分与UUID优先调度210项通过，新增题间动态降并发与4题验收暂停，验证结果以启动审计记录为准。源题1013单轮/SHA一致。准备8296/8876和8297/8877，新网关18148八槽，独立库/派生缓存，共享只读快照媒体；缓存放/dev/shm，重启后按保存向量重建。旧8294/8874及119保持。本节时点未发QA/Judge，部署验收后才启动。见产品项目audit/20261126-flash-dual-baseline-launch/README.md。


## 2026-11-26｜双基线预算与并行实验计划冻结

用户确认大预算沿用100模型／600工具，有限预算20／30，模型和工具各预留2包含在总额内，搜索100／其他500，无独立看图翻页限次；系统推理开启。两组正常路径均先planner、推理全工具，保持相同策略；无需重复移植planner。显式固定100决策步，避免默认随模型额度下降到20造成额外变量。答题模型按现有网关关思考，完整生成参数待预检冻结。

固定关思考相册快照复用；两组全1013各4题并发。调度4代表→39云模型症状→40压力候选→930，1013唯一且前83集合与旧筛查一致，清单和SHA已生成。005用两组基线子集作20／30和100／600对角，新增100／30、20／600分离额度影响；首批确诊后可先做，无须等全量结束。002先定位真实送图／字段证据／答案使用路径再实验。外部豆包Judge额度待实测，先QA保存答卷，恢复后优先83再全量补评分，待评分不作0分。

北京时间2026-11-27 17:00前汇报；09:00冻结候选、15:00统计快照。当前仅计划与源码核查，未部署、未发QA/Judge。已有RequestBudget共享计数与reserve=2，生成适配器准入已接；真实20／30边界、内部核验角色、QA-only、有效并发和副本检索是启动前验收。两基线运行后代码冻结，消融在独立实例；.119high与旧分保持。用户原4份代码修改保持。

产物：产品项目`audit/20261126-flash-dual-baseline-plan/{README.md,planned-conditions.json,execution-order.json,order-validation.json}`；旧统一入口已指向新计划，旧正文归档。下一步实施共同代码同步和两组4题预检，再登记全量长任务。

快照已验收：wake `f5771440-9f93-4a98-b905-79bed517ec1d`已处理，无待续快照任务；见产品项目audit/20261126-flash-baseline-freeze/freeze-acceptance.json。

## 2026-11-26｜相册固定验收完成

快照atm-flash-no-thinking-final-20261126-v1在.100 snapshots独立保存，约5.6GiB；SQLite quick_check、18表与原库一致、25441文件/14407内容inode独立且只读、499源码成员SHA全部通过。原3759图/533视频/6742邮件、13356资产/观察、4324事件、6989视觉/31036文本向量、71122节点/292835边及23原因果边保持。0新模型/嵌入请求，三服务原PID保持，QA0。

核验脚本d969e62e先本机Ruff/compile提交→100SHA18d0bff2/compile→真实只读验收18.705秒。freeze760344d8/06ded813/d969e62e及文档已完成远端验收，推送回执见同审计目录freeze-push-receipt.json，用户四原改动保持。产物见产品项目audit/20261126-flash-baseline-freeze/{RESULTS.md,freeze-acceptance.json,acceptance/independent-verification.json}。源SQLite/媒体和快照均不再操作。

恢复发现assets.path均绝对路径，13356项可映射到归档。克隆QA前仅在可写副本映射旧根到新根，隔离旧导入/清理作业；从6989原向量建副本Qdrant，不打开在线缓存、不重新嵌入。详见恢复与基线使用.md。下一步4题冻结QA配置→全1013改前基线→候选确诊/专项组合→优选全量，本次回调不发全量QA或移植planner；97803b70未部署，119high/Oracle/旧分保持。下方“待快照验收”为历史状态，以本节为准。

## 2026-11-26｜最终Flash相册快照与psh planner核查

用户要求固定.100关闭思考最终相册后准备Qwen3.8 Flash改前基线，并核.119 Github下psh。只读确认`/home/asus/Github/sentrix-psh`为psh/a5daf519、干净；8872当前无监听，主仓库main和image-memory-v3另列。现有两模式均有planner，普通按需求冻结工具，推理全工具；无需移植旧planner。当前cloud普通profile可次数不限，网关固定enable_thinking=False，工具/预算/实际模型思考应分别登记。

新增freeze_album.py及3测试，提交760344d8；Ruff/测试与远端编译/SHA3b63520b通过，只传100 repair-ee6594ae/freeze-20261126-v1。备份SQLite并独立复制媒体，保存权威向量/词法/图谱和实际release源码，不打开在线Qdrant、不改release/重启。快照IDatm-flash-no-thinking-final-20261126-v1；当前待独立wake终态验收。克隆评测前用SQLite保存的向量建副本缓存并核检索，不新请求嵌入。线上三PID保持，QA0、.119high与Oracle保持，用户4份原改动不变。

完整证据和新顺序在产品项目audit/20261126-flash-baseline-freeze/README.md：4题预检→选定planner/端侧参考有限预算下全1013改前基线→79候选确诊和专项/组合→最优全1013。8决策步/6工具/2搜索/3精读/180秒是现有参考配置，实际profile与原独立model_calls未配置必须登记；不把历史全工具大预算当同条件。97803b70等需求改动不提前混进baseline。快照回调后核真正完成、文件及记忆SHA，更新两边T006/AGENTS并push；不要重放现有输出目录。基线QA具体启动配置另冻结，此轮未发QA/Judge或部署业务改动。

## 2026-11-25｜用户明确模型识别缺口不阻塞结项，停止OCR追加

当前结论：.100关闭思考相册的构建与工程修复已完成。用户明确原图不清、模型自身能力造成的识别不准无需继续纠结，取代上一节“必须应用三处OCR后再结项”的安排；本轮停止追加识别和写回，三处保留为模型/源图质量限制。

wait `27d72ee3-8101-4fef-a085-c34f905f616c`已处理，3候选成功返回（service4.288秒），随后首菜单帧英文区域仅追加1次只读请求（2.155秒）。4次均实际qwen3.8-flash、关思考、4096上限、HTTP200/stop；3216输入＋244输出＝3460token。请求原包保存实际PNG，源SHA/观察前后断言通过，未发现送图或返回链路故障。候选仍有错误菜单行，证据支持清晰度和模型识别限制，未将候选格式通过等同于内容正确。

所有候选、排除理由、图像和原包保留在`ocr-final-stage-review/ocr-final-targeted`，均未写入相册、索引或图谱。取消未部署的OCR应用草稿，不继续发请求、申请新wake或重做内容。`stage_final_ocr.py` c534999a已通过6测试/ruff/compile及远端SHA，聚焦英文只读脚本33e84f9d本机ruff/compile和远端SHA/执行通过。两脚本仅在repair目录，release/三服务PID保持。结项证据`ocr-final-closeout.json`，结果`RESULTS.md`；本轮源码/交接提交推送回执另存。

延续此前有效验收：11034原素材（3759图/533视频/6742邮件），259视频恢复、52视觉/5描述和2291摘要补齐，图谱71122节点/292835边、23原因果边保持，摘要占位及事件图谱差异均0。三处OCR仍未可靠恢复；本轮没有把它们标成已修复。.119high未操作，Oracle87.018756不重跑，QA/Judge/消融0，题库与线上分保持。此处工程工作结项，不启动后续消融。

## 2026-11-25｜三处OCR定向取证（历史安排，已由上节结项决定取代）

用户明确要求针对性解决三处OCR并完成最终相册记忆收尾，取代此前将这3处单列留待质量分析的安排。范围固定为两菜单视频帧ad16/042和街摊816图，不扩展全库。两帧原360×480，餐盘遮挡菜单；街摊原750×1000，前轮225×210小裁图菜单识别有编造。新做透视校正/插值放大，分别880×600及1000×850，保留原文件，禁止补造不可辨认/遮挡文字。

只读候选脚本`stage_final_ocr.py` c534999a/SHA8ea0f660d387b685f925e6fc39c8187c42374bb7d493c65f6aad90250833413b，6测试/ruff/compile和100SHA/compile通过。新wake `27d72ee3-8101-4fef-a085-c34f905f616c`，unit `sentrix-qwen38-ocr-final-stage-20261125`，回执`ocr-final-stage-launch.json`；只做3次Flash/关思考4096请求、3并发，保存校正图和原请求响应，不写相册。候选逐行对原图核，复用成功响应后只补OCR并同步文字/词法/图谱观察投影；原事件摘要与其他成功内容保持。遮挡/无法辨识区域如实记载，不手填GT、不用模型自称准确作为验收。

前次图谱71,122节点/292,835边、23原因果和摘要占位/差异0保持，.119/Oracle保持、QA/Judge/消融0。本轮代码仅repair目录，服务不重启，不复制整库。待候选终态后定向应用核实片段并最终核索引/原文件/白名单保护，再更新RESULTS；此轮期间最终建库收尾状态为进行中。

## 2026-11-25｜.100 Flash建库工程结项，保留OCR质量缺口

最后图谱同步wait `4415faaf-7f69-4852-9e8a-1c858916cb59`成功，service26.503秒。原子发布核实差异后为71122节点/292835边；23原因果边及无关图行原字段保持，15类非图谱表SHA保持，0新生成/嵌入。只读最终扫描：摘要占位0、事件/图谱摘要不一致0，活动测评任务0，三PID保持。验收`graph-refresh-apply-review/acceptance.json`与`apply/content-tail-final.json`，结果总览`RESULTS.md`。

本次.100关思考相册的构建和工程修复已完成：3759照片/533视频/6742邮件，259失败视频/955帧、52视觉/5描述、955新+1328旧+8过时摘要已核。旧ad16/042两帧和street816图OCR仍未恢复，另3图仅部分核实片段，列为识别质量缺口；历史HTTP/超时/length保留，未声称逐调用事实全审计。停止用这些质量问题延长建库工程状态，后续视觉策略按原需求单独评估。

未启QA/Judge/消融，不改题库线上分；.119high未操作，Oracle87.018756保持。后续按已定代表题→固定问题子集→最佳组合全1013的独立计划推进，当前不自动发起。4415faaf已人工核终态并验收，若稍后重复回调，直接读取本验收，不重复stage/apply。代码验收后提交推送并记录回执，用户四份原改动保持。

## 2026-11-25｜图谱差异来源已核，发布局部投影

只读wait `c6808725-ff81-413b-a9c3-494ff9a04eb9`运行30.597秒成功，17类表SHA保持。差异为295新增节点、2378更新节点；更新包括2291摘要、28条仅实体关联变化的事件、57观察、2对象汇总节点。51条实体关联变化事件均与已修视觉关联，28条额外事件摘要未变。新增170事实/125概念均来自已补视觉。图片/帧对象关系新增2485、删除959，经补齐前后原生产邻接投影逐条复算一致：对象补齐进入按时间排序的有限窗口，替换部分旧邻居。其余新增为622概念提及/170事实证据边。旧南瓜实体当时未进图，当前已拒绝；本轮按纠正后的权威记录投影。证据`graph-refresh-stage-review/{acceptance.json,graph-refresh/review.json}`。

末次因果构图精确窗口内40批因果请求及4健康请求全部HTTP200/stop，0错误/非健康截断；原23因果边保留，早期429/500未延续为最后重建的请求缺口。本轮不重评因果，0新生成/嵌入。

局部发布脚本`apply_graph_refresh.py`提交272c7e48，本机7测试/ruff/compile、100SHA/compile及只读来源核验通过。新wake `4415faaf-7f69-4852-9e8a-1c858916cb59`，unit `sentrix-qwen38-graph-apply-20261125`，回执`graph-refresh-apply-launch.json`。仅原子增删改冻结差异，保护原23因果原行及所有无关行，15类非图谱表SHA保持，最终应为71122节点/292835边。更新行记局部revision，未变行保留原revision及时间；无release修改/服务重启、无整库备份。当前仅完成派发，实际写入/验收待回调。

接手先验apply终态与事务真实状态，再用只读tail核摘要/图谱差异并收尾历史异常实际影响；旧两帧及街摊OCR仍未恢复、另3图仅部分核实。保持.119high、Oracle87.018756及三PID；QA/Judge/消融0。955+1328+8摘要与52视觉/5caption成功不重做。d8652581/d33e032f/272c7e48及交接待远端apply验收后push；c6808725已处理不重挂。

## 2026-11-25｜五描述与八摘要验收；转入图谱只读差异核对

wait `3d342a7e-bec7-4583-b6bf-284368807e53`成功，service18.185秒。5caption直接复用、success SHA保持；8旧图片摘要完成，8次实际Flash/关思考4096/stop，无失败截断，5253输入＋984输出＝6237token。逐条与当前caption/activity/OCR和真实时间地点核主要事实，截图CPU14%、106/128GB和82%均有OCR依据。success与SQLite、2048事件向量及17类非目标保护通过，原955+1328摘要保持。证据`photo-content-tail-resume-review/{acceptance.json,photo-content-tail}`，所有旧失败史保持。本机截至d8a6227b已push并核上游相同SHA。

新增只读`stage_graph_refresh.py`，用生产BuildMemoryGraph和SQLite仓储生成当前节点/普通边投影，CaptureGraph接住结果，仅存差异、无相册/图谱写入；不创建Container、不打开Qdrant。causal_judge=None避免重评，原所有asset_causes_asset:*边完整保留。三生产构图模块SHA与本机一致。两项新增测试、ruff/compile通过，提交d8652581后传100 SHA888493f33e2a27e0d1409ba0043fb75ed07e2559cc13f72e39171bb1b1e49df9及编译通过，release/服务保持。

独立wake `c6808725-ff81-413b-a9c3-494ff9a04eb9`，unit `sentrix-qwen38-graph-stage-20261125`，回执`graph-refresh-stage-launch.json`；输出100 `content/graph-refresh/{before,proposal,request-audit,terminal}.json`。预期需同步2291事件摘要及补内容/纠错观察、错误实体/概念/fact和撤回关系的投影；实际差异逐项核来源后再局部写图。暂存前后17表SHA相同为只读检查。最后一次图谱MEMORY_GRAPH精确起止取末视频job终态，网关原请求按该窗口核HTTP/截断，不从早期429/500推断最终缺口。

旧两帧与街摊OCR仍未恢复，3图仅部分核实文字；历史HTTP/超时/length具体影响仍待最终内容审计。保持8294/8874/网关PID，.119high与Oracle保持、QA/Judge/消融0、题库线上分保持。无scope finalize/重建模型因果、无整库新备份。d8652581及交接待stage验收后push；3d342a7e已处理不重挂。

## 2026-11-25｜五描述及索引验收通过；修正摘要来源类型判断后接续

wait `5db4bd99-051a-4436-9b92-5bf5297075e5`运行7.269秒后退出1。真实success为5条caption，8条摘要均未发起模型请求且正文保持。原因：SQLite中的source_type=NULL经生产仓储`_row_to_event`转为空字符串，新增修复脚本以None比较导致失败。修正期望值采用相同规范化，不改数据库原字段。回归使用真实仓储映射覆盖NULL/空串/video_scene及嵌入失败复用；30项相关测试、ruff/compile通过，提交4e372572。两脚本仅同步repair目录，100编译/SHA及只读验收通过；未改release、未重启。

`verify-captions`已核5条success与当前SQLite逐列一致，仅caption/revision/updated变化；原activity/objects/facts/OCR等保持，源文件SHA、两观察文本向量/关联event投影与词法通过。17类非目标表行数/SHA均保持，含原955＋1328成功摘要；8待补事件与before逐列保持、无模型请求。证据`photo-content-tail-review/{acceptance.json,caption-verification.json,photo-content-tail}`；原失败终态和所有成功记录保留。

新wake `3d342a7e-bec7-4583-b6bf-284368807e53`，unit `sentrix-qwen38-photo-content-tail-resume1-20261125`，回执`photo-content-tail-resume-launch.json`。resume校验原冻结计划并跳过5success，只做8未开始摘要；Flash关思考128K/4096/4并发和原提示词保持。新进度/终态在`content/photo-content-tail/resume-1-{progress,terminal}.json`，原terminal/progress保持。后续先核真实success/原包和8摘要事实，再验文本索引与非目标保护。中断仅接失败阶段，不能再整批重放resume。

图谱2283事件节点、5观察及旧错误投影同步与最终因果/历史失败审计仍待收尾；旧2帧及街摊OCR未恢复。8294/8874/网关PID保持、.119high不碰、Oracle87.018756不重跑、QA/Judge/消融0、题库线上分保持。/home仅1.7G，不复制整库。代码4e372572及前轮未推提交待远端摘要验收后push。5db4bd99已处理不重挂。

## 2026-11-25｜五张描述候选核验通过，接续局部内容收尾

wait `05503437-84a2-4346-80e3-009cf8c71feb`退出0，真实service运行4.375秒；5原始请求响应均实际qwen3.8-flash、关思考、4096输出上限、stop，无失败截断。共4020输入＋317输出＝4337token。逐张对原图核验后，梯田观景台描述删除“黄昏时分，”和“或架着三脚架”，分别因为不能确定晨昏、图中不足以支持多人架三脚架；其他候选保留原响应。选择与原包SHA在`partial-caption-review/{acceptance.json,partial-captions/reviewed-selection.json}`，未手填新描述或读取GT。

新增`finish_photo_content.py`，只补这5观察的caption及文本/词法/关联event投影，保留原有activity/objects/facts/OCR等成功字段，不重跑实体facts抽取；复用5响应，0新生成。随后仅重做冻结8条失效旧图片event摘要并同步2048维episodic向量，原观察/提示词和Flash关思考128K/4096/最多4保持。`repair_summary`只新增显式source_type参数，默认video_scene保持，本轮8项显式null。29项相关测试/ruff/compile通过，提交cf5cf99a；100两脚本编译/SHA通过，原repair_content另存归档，不改release、不重启。详见`photo-content-tail-deployment.json`。

独立wake `5db4bd99-051a-4436-9b92-5bf5297075e5`，unit `sentrix-qwen38-photo-content-tail-20261125`，输出100 `content/photo-content-tail`，回执`photo-content-tail-launch.json`。先冻结局部before和17类非目标表行数/SHA，再写5caption/8摘要；复用before-legacy.db，不复制整库。运行后的storage/index校验与8摘要事实验收分别记录，终态`completed_pending_fact_review`仍须对原证据核事实。中断只续失败阶段，已成功响应和success保持，不重放整个run。

原1328旧摘要与955新摘要保持；图谱2283事件节点和相关观察/错误投影同步、最终因果批次与历史HTTP/length实际影响待本轮后处理。旧2帧及街摊OCR未恢复，3图仅部分核实文字。8294/8874/网关三PID保持、.119high不碰、Oracle87.018756不重跑；QA/Judge/消融0，题库线上分保持。05503437已处理不重挂。c2552fae/e2c9e6ae/cf5cf99a及交接提交待远端验收后push。

## 2026-11-25｜1328旧场景摘要补齐验收；转入五张照片描述缺口

全量wait `33fdc4e6-72d1-418b-9324-87aaf91dba67`退出0，service耗时607.547秒，新完成1324、复用4小样，1328去向唯一完整。全部1328 success与SQLite逐列匹配，原输入观察保持、2048维事件文本索引齐全；1328原请求响应均实际Flash/关思考/4096/stop，无失败/截断或重复请求，含小样761358输入＋158605输出＝919963总token。小样4success SHA保持。逐列保护检查确认白名单外资产/观察/视觉/955新摘要/实体/词法/图谱保持。原包、本轮终态/verify与独立验收在`legacy-summary-full-review`；8条系统抽样及最长输出对照原证据，未发现旧污染输出标记，未宣称逐题人工验全部事实。

新的tail扫描占位摘要为0；2283个图谱事件节点仍需在内容收尾后同步。51失败图关联52事件中，已根据当前观察逐项确认8条旧摘要声称缺视觉信息而实际caption已有内容，冻结`stale-linked-event-candidates.json`，source_type均null，后续仅这批按原观察局部更新，不改其余成功摘要。原生产title/activity各20字、summary240字裁切规则保持，较长模型原文在raw留存。

五部分观察原图已目视：教堂中殿游客、梯田观景台拍照、树纹马赛克圆盘与木椅、木墙画作与笼状灯罩、灌木与围栏庭院。新增只读`stage_partial_captions.py`提交c2552fae/SHA c316c8ebd4c52eefebebfb40708f72afcfb64c591a3b9157e70289545d07aba6，本机ruff/compile及100SHA/compile通过。每图仅生成<=120字caption候选，禁止OCR/姓名日期地点推断；用EXIF方向的原图缩至1280保留原件SHA，4并发、原Flash关思考128K/4096。只暂存原请求响应/候选/预览，不写相册，既有activity/objects/facts等保持。新wake `05503437-84a2-4346-80e3-009cf8c71feb`，回执`partial-caption-launch.json`；候选需对图核验后再补caption、文本/词法和关联投影。

5图与8过时摘要修完后，再按原生产投影最小同步图谱，保留成功因果边；先核最后一次图谱构建的失败批次，不能将早期失败自动推作最终图缺失。仍保留旧2帧及街摊OCR未恢复、3图部分核实文字、历史HTTP/超时/length实际影响待核。复用before-legacy.db与局部before记录，不复制整库。8294/8874/网关三PID保持，.119high不碰，Oracle87.018756不重跑；QA/Judge/消融0、不改题库线上分、不scope finalize、不另建Container。33fdc4e6已处理不重挂；代码截至3d7c75c6已push，c2552fae本轮待远端候选验收后push。

## 2026-11-25｜旧场景摘要4小样验收，接续剩余1324条

小样wait `5d012f12-2158-4270-9fd1-58314c1e5bcd`成功，service耗时4.627秒。4条实际Flash/关思考/4096/stop，无失败截断，2310输入＋517输出＝2827总token。摘要逐条与提交的观察/真实时间地点核对：摩天轮骑行、泰桥水域、灰色金属结构外海岸、开罗车辆校徽；没有把疑似机翼确认为飞机。4 success与SQLite逐列一致，均补2048维episodic向量。生产activity字段本来裁到20字，原model长activity保存在raw，全文summary完整；该既有投影规则本次不改。

只读脚本`verify_legacy_summaries.py` e962f720/SHA 4a08edb37960bcab5d658ea330df83a6efbfacd67b42945fd20f0765b3aaba2c，ruff/compile、100SHA和真实验收通过。对before-legacy.db：4320条非本轮事件逐列保持（含955成功新摘要及1324未做旧摘要），13356资产/观察、6989视觉、实体/属性/关系、图谱节点边、词法及证据关联保持；文本向量只允许本次4事件episodic改动。完整原请求响应、4success、保护结果和独立验收在`legacy-summary-smoke-review`。后续可用同脚本验全1328，检查所有success/raw及白名单外保持；不套用旧3369事件全保持断言。

全量继续同一1f188830脚本/SHA d171c18c，仅扫描固定1328清单、复用4成功，实际补其余1324；关思考128K/4096/4并发、原提示词。独立wake `33fdc4e6-72d1-418b-9324-87aaf91dba67`，回执`legacy-summary-full-launch.json`，输出100 `content/legacy-scene-summaries/full`。原smoke成功/raw不重做，失败保留且按阶段处理；completed_with_gaps退出1需逐项核验。复用独立before-legacy.db，不新增整库备份或复制；/home余量1.8G记录保留。

另5部分caption、2旧帧和街摊OCR、失效旧事件摘要、历史HTTP/超时/length影响，以及最终图谱节点/因果批次仍待收尾。4条新摘要后图谱未同步，完成本批再做最小续接。8294/8874/网关原三PID保持，.119high不碰，Oracle87.018756不重跑；QA/Judge/消融0，题库线上分保持，不scope finalize、不另建Container争Qdrant。5d012f12已验处理，不重挂。

## 2026-11-25｜四图纠正验收通过，1328旧场景缺摘要独立冻结

四图纠正wait `956ce08c-6dad-48c8-a235-50a51b275666`运行2.584秒成功，0新生成请求。只读验收确认52/52视觉、955/955新摘要逐列匹配success；52原文件SHA、观察文本/词法及955个2048维事件索引通过。对before-apply.db：仅4观察、12文本向量更新；13356资产、6989视觉向量、4324事件正文及facts0行全部保持。6实体仅更新时间，17属性/8既有关系及4新关系逐项核为该图合法证据追加或错误实体撤回；错误南瓜实体rejected、2属性rejected、2关系retracted，错误图/事件关联已移除。其他实体提及保持。证据`visual-apply-v2-review/{verification,content,acceptance}.json`及完整apply归档。三图仅核实原模型文字片段，街摊OCR仍未恢复；旧两帧OCR缺口保留。

独立冻结`legacy-summary-plan.json`：1328条旧video_scene占位摘要，与此前tail完整清单UUID一致，全部有caption；排除已成功955新摘要。独立备份在100 `content/legacy-scene-summaries/before-legacy.db`，不改原955计划。4小样按原caption长度选短/中/长输入，涵盖草地摩天轮、桥梁水域、疑似机翼水域、车辆校徽；用于检查不同输入长度和事实不确定性保留，未读取GT。

新增`repair_legacy_summaries.py`沿原repair_summary/execute路径，只补冻结事件及其episodic文本向量，成功响应复用；校验原观察未变，成功项跳过、既有失败保留，单项输出失败隔离，配置/索引/数据库异常停止。本机5新增＋既有相关共28测试、ruff/compile通过，提交1f188830；传100 SHA d171c18c4f449a75d54b1653ee904fdcae90b85b009543483d1e3761d568c488及编译、freeze验收通过。只新增脚本，无release更改、无服务重启。独立小样wake `5d012f12-2158-4270-9fd1-58314c1e5bcd`，回执`legacy-summary-smoke-launch.json`；结果待回调核验，小样通过后另挂wake接续其余1324条。模型仍Flash/关思考128K/4096/最多4，原提示词保持。

后续对before-legacy.db按1328事件/对应文本向量白名单验收，旧inspect_content_recovery的原3369事件全保持断言不能用于此后阶段；955新摘要必须逐列保持。新备份后/home余1.8G，后续复用此备份，勿重复下载或复制整库；必要原包保存到独立目录。另5部分caption、关联旧事件失效摘要、旧错误/length影响、图谱节点/因果批次同步仍待收尾。8294/8874/网关原三PID保持，.119high不碰，Oracle87.018756不重跑；QA/Judge/消融0，题库线上分保持，不scope finalize、不另建Container争Qdrant。956ce08c已处理不重挂。

## 2026-11-25｜区域取证已核；四图局部纠正与1328旧场景缺摘要分开收尾

已先登记wake `956ce08c-6dad-48c8-a235-50a51b275666`派发`sentrix-qwen38-visual-apply-v2-20261125`，回执`visual-review-v2-apply-launch.json`；本轮只复用已核验模型响应做4图纠正及索引，0新生成。登记waiting，实际结果待终态验收。

只读wait `8d159645-736b-4b04-b6af-6834e4ca45b6`12.539秒结束，7次均Flash/关思考/4096/stop，2680输入＋610输出＝3290总token；5候选格式通过、2未通过，未写相册。逐图核验后仅选原模型返回中可确认的行：菜单图只留招聘两行；街摊OCR全部不采；柜台告示选5行，海报只留编号/标题/ECCV。其余错品名/价格/作者/机构不采，不补写人工转录；两全景描述删无依据杂物和等候推断。完整原包/裁图/逐项排除原因与SHA在`visual-review-v2-review/{visual-review-v2,acceptance.json}`及`reviewed-selection.json`。

新增`apply_visual_review.py`仅纠正4观察：补78a95b5d74d8缺描述；街摊更新描述、去错误南瓜和招牌facts并清空OCR；另两图保持可用描述、替换为核实文字片段。三条有限OCR标`partial_verified_excerpts`，街摊标OCR未恢复；不称全文OCR恢复。备份旧success和写入前整库至`visual-review-v2/apply`，复用现有响应，0新增生成请求，仅走现有文本/词法/实体索引链。已查事实表为0；误识别南瓜实体`entity_3b03bd7b0e1e`仅关联该图，单独归档后置rejected、属性置rejected、撤回两关系、移除该图/事件错误关联，实体和失败原包保留。脚本0ad3f085/SHA b6d9dbfa6589ddd45be2d6fde7db321c7667bb8e9f447ec9cabca49b9e2aedc7，本机32测试/ruff/compile及远端SHA/编译通过。只新增脚本、更新只读tail probe，不改release或重启。

只读tail probe纠正了旧占位判断：原通用占位标题集合未包含“视频场景 N”，加查`视频场景 · %`发现**1328条原成功视频的场景仍只有起止秒数**。这批在原3369事件内，尚未修；955新场景内容摘要已保存且不重做。当前图谱构建于12:22:50 UTC，955个事件节点摘要落后于events，后续需要局部同步；失败因果批次另核。五条部分观察确有activity/objects/facts，仅caption空，须保留成功字段、单列补缺，不整体覆盖。51原失败图关联52事件中，另有旧摘要仍声称缺视觉信息，须按实际观察筛确有失效项；不能把非空当已完整。证据`visual-review-v2-review/tail-before-apply.json`。前一份`tail-before.json`的summary_gaps=0仅按较窄占位集合，历史保留，不作为全库无缺口结论。

接手验四图实际修改、success/SQLite/文本/词法及错误实体撤回，955成功摘要和所有白名单外内容对本轮`before-apply.db`保持。然后冻结1328真实缺摘要清单，沿现有repair_summary局部续接、先小样后分批；另5 caption、旧错误/length与两OCR未恢复、关联旧事件失效摘要和图谱/因果收尾继续。新长任务先独立wake。8294/8874/网关三PID保持，.119 high与Oracle87.018756保持；QA/Judge/消融0，不改题库线上分，不scope finalize、不另建Container争Qdrant。8d159645已处理，不重挂。

## 2026-11-25｜955摘要已保存；四图OCR未通过事实核验，改为先暂存区域证据

已先登记独立wake `8d159645-736b-4b04-b6af-6834e4ca45b6`，派发`sentrix-qwen38-visual-review-v2-20261125`；回执`visual-review-v2-launch.json`。登记状态waiting，结果待回调核验。脚本提交cec5a49b、远端SHA `6be5d4155e86916cf9af06bd1b72f863fd22ddbeb035aa18864e882d1fa4b086`和编译通过，仅新增暂存脚本；无相册写入或服务重启。

wait `228ea346-d1be-468c-ba8e-18c054239ca8`运行48.507秒，6项写入、1项输出截断，实际51/52视觉＋955/955新场景摘要保存，与success逐列匹配；此前48视觉/952摘要保持。白名单外资产13356/视觉6989/观察13304/旧事件3369/文本29932逐列0改0缺，52文件SHA和索引检查通过。8次原始调用均Flash/关思考/4096，7 stop＋1 length，共6314输入、8339输出、14653总token，无思考正文。8294PID4191434、8874PID2427495、网关2427487保持、在途0、测评空闲；远端release为文件副本无Git元数据，本次以既有脚本SHA核对版本。证据`content-gap-retry-review/{gapretry-reviewed,acceptance,prior-success-preservation}.json`与`gap-retry-v1`完整原包。

三条新摘要逐条对原观察通过：女子遛狗、疑似猫科棕色动物行走、约旦夜间灯光；姓名未编造，时间地点和原观察的不确定性保留。四图仍有内容缺口：78a95b5d74d8菜单重复续写至4096未写；816c96df9415街摊把椰子写成南瓜且编造招牌/菜单和对应facts；abd37b0e8d4c场景描述基本可用，OCR有品名/价格错配；75deb3249002场景/标题可用，OCR编造机构/作者/正文。后三条虽已写入，视觉事实验收未通过，不能计为已修好；须核对应fact/实体/索引投影，勿只换OCR遗漏其衍生记录。

新增`stage_visual_review.py`仅对上述四图生成7个候选：两次全景描述禁止读字；五次原图裁剪OCR，每次最多6行180字。裁剪保存原SHA、EXIF朝向后的坐标与图像SHA；保留原媒体；输出schema仅筛格式，事实仍对原图核。脚本不创建写入仓库，只读取当前观察并在结束复核相同；候选保存在`content/visual-review-v2`，不发布success、不写相册，不把区域OCR称整张图全文恢复。本机相关29测试、ruff/compile通过。同步前提交、核远端已有SHA与目标路径，新增脚本核SHA/编译后由独立wake启动；服务/release/模型配置不改。

接手先读新终态与候选/裁图/原包，核真实model、usage/finish，再对图审事实。通过后仅在白名单内补缺或纠正已证实错误，先备份旧success/raw，并同步文本/词法、事实和关联投影；955成功摘要保持。旧ad16dcecda08/042fdf27e328两OCR仍未恢复，另5部分观察、旧HTTP/超时/502/length实际影响、51原失败图关联旧event摘要和因果图同步仍待核。禁止重放旧定向脚本、全scope finalize、另建Container争Qdrant或重启。.119 high建库与Oracle87.018756保持，QA/Judge/消融0。228ea346已处理，无需重挂。

## 2026-11-25｜1007项均有去向，48视觉/952摘要保存；仅重试7失败项

wait `3ae08615-8a44-4da9-a7cf-3cecd825d11f`正常处理至`completed_with_gaps`，7分23.830秒、退出1为保留缺口。1007条去向唯一完整（52视觉＋955摘要），新完成898摘要，累计48/52视觉＋952/955摘要保存且与success逐列一致。52文件SHA、已保存观察文本/词法和952个2048维事件索引通过；白名单外资产13356/视觉6989/观察13304/旧事件3369/文本29932逐列0改0缺。稳定三PID/配置保持、在途0，未新QA。证据`content-resume3-review/{inspection,terminal,acceptance}.json`。

7缺口为4照片生成失败（78a95b5d74d8/816c96df9415重复OCR length、abd37b0e8d4c上游JSON400、75deb3249002返回[]）及3摘要（ef5cddefa5ad/d288e05deee5/d787d97ea1f7格式/字段失效）。后三者原输入正常，输出偏离、示例人名混入或仅video_summary，不允许据模型自称将输入归为攻击。4原图已目视，为菜单/街边甜品摊位/菜单柜台/会议海报，保留图片；7项原失败raw均完整保留。旧ad16dcecda08/042fdf27e328两OCR仍未恢复，独立列项。

针对7项的一轮修复脚本`retry_content_gaps.py`初版1ed8db70、复用已有失败分类8efcf712，本机23测试/ruff/compile通过、传100核SHA `aab5092f717848edd1509c0e3809de3418bc234b10ddb3a04188a364a5ca9d0a`及远端编译通过。仅失败照片在原观察提示后补1000字OCR上限、不顺延编号价格及不确定不抄；仅失败摘要改为无示例人名的同义事实约束并开启JSON对象格式，输入观察/participants/真实时间地点保持。repair_content新增独立response_json开关且保留摘要必需字段校验，SHA `fa0fbb0637e0375ee6960a4c3a1c553f0a3d3491577015446caca9f7e0eb63ca`。仍Flash/关思考128K/4096/4并发，不改活动release或重启。方法变化只作用于失败7项，后续模型对比须保留此构建修复记录。

已先登记wake `228ea346-d1be-468c-ba8e-18c054239ca8`，启动`sentrix-qwen38-content-gapretry1-20261125`，回执`content-gap-retry-launch.json`，新raw与intent在`content/gap-retry-v1`。成功后才将新success发布原位置并带定向证据/方法，不覆盖原失败raw；既有48/952成功不重做。此脚本intent存在即拒重复，出错后按真实阶段诊断。下一步对4新OCR/描述逐张核原图，3摘要逐条核原观察与时间人物，再检查索引/白名单外保护。只读inspect原始请求统计不含新gap-retry目录，需另核定向raw。

尚不能验收相册内容：7失败待定向结果，旧2OCR、另5部分观察、旧错误/超时/502及length落库影响、51原失败图关联旧event摘要和最终因果图同步仍待核。保持原3759图/6742邮件/274旧视频成功与历史，不scope finalize、不另建Container争Qdrant、不重启。.119high建库与Oracle87.018756保持，QA/Judge/消融0、题库线上分保持。3ae08615已验处理不重挂。

## 2026-11-25｜视觉48项保存，摘要54项；隔离缺字段摘要后接续900项

wait `4691994e-79c9-4c35-8aaf-227b9749c09a`运行52.293秒后在摘要模型输出缺title/summary处触空AssertionError；新增16视觉、52摘要，现48/52视觉和54/955摘要保存，逐列与success匹配。四条既有视觉失败未重试；旧两帧OCR仍未恢复。失败摘要`evt_ef5cddefa5ad`收到合法女子遛狗观察，输出却称输入污染、编造王建国与6月15日等内容并缺必需字段，未写入；不能把模型的自述当输入确有污染的证据。精确请求/响应在`content-resume2-alert/evt_ef5cddefa5ad`。

只读inspect确认52原文件SHA、白名单外资产13356/视觉6989/观察13304/旧事件3369/文本29932逐列0改0缺；41关联旧event文本投影已逐项核为合法观察同向量，旧event正文保持。在途0、测评空闲、型号/思考无漂移，稳定三PID保持。验收仅为部分写入保护，未做全库内容质量验收；证据`content-resume2-alert/{inspection,terminal,acceptance}.json`。

本机55a2421b将模型输出失效归为专用`ModelOutputError`，统一覆盖截断/空正文/非JSON/缺或非字符串title-summary/占位标题/缺caption，替换调度中的错误字符串清单；型号/思考/索引/DB及其余HTTP故障继续停止。原模型、生产提示词和写入逻辑保持。20测试、ruff/compile通过，两个脚本同步100并核SHA、远端编译通过：repair_content `13f803f107cd2b5513302e12bc4c6b8f0518f2f6c9188fdcbad9c42a8d62645b`；resume_content `1c6f37d39d2afd7cce6434a32d6b8a3f144d530c2568e6bb6c53ed43f9c7b59f`。仅部署独立脚本，活动release不改、服务不重启。

已先挂wake `3ae08615-8a44-4da9-a7cf-3cecd825d11f`，启动`sentrix-qwen38-content-resume3-20261125`，输出`content/resume-3`，回执`content-resume-3-launch.json`。复用48视觉和54摘要，保留4视觉＋1摘要生成失败，接续900尚未处理摘要；Flash/关思考128K/4096/4并发保持。登记waiting仅表示派发；completed_with_gaps/退出1需按缺口核验。

接手按实际success核（退出前在飞完成可能未列progress），保留所有成功raw与失败历史；只补失败/缺失，不整批重跑。内容真实性须结合原图/原观察核异常，输出字段通过不等于事实通过。剩余4视觉/1摘要失败、旧两OCR、5部分观察、旧错误/截断影响、原失败图旧事件摘要及因果图同步仍待收尾。不能scope finalize、重启或另建Container争Qdrant；.119high建库及Oracle87.018756保持，QA/Judge/消融未启动、题库线上分保持。4691994e已处理不重挂。

## 2026-11-25｜上游JSON生成中止已定位，接续16视觉与953摘要

wait `8e2f1652-888f-4d4e-9d8e-86237d061285`运行37.264秒后HTTP400失败，实际新写8视觉，当前32/52保存且逐列匹配；摘要仍2/955。上游错误原文为`invalid_parameter_error`/“Model output became abnormal while generating a JSON response for response_format. The generation was aborted because the partial output may be incomplete or invalid JSON.”，说明该次生成被中止，不能据状态码归因为配置参数错误。目标`asset_abd37b0e8d4c`未写入；另`asset_75deb3249002`仅输出`[]`，也未写入。连原两length共4条生成失败保留；16条尚未开始。旧两帧OCR仍未恢复。

只读inspect核52文件SHA、32成功after、2摘要及白名单外资产13356/视觉6989/观察13304/旧事件3369/文本29932逐列0改0缺，型号/思考无漂移、在途0、测评空闲；8294/8874/网关PID保持。证据`content-resume1-alert/{inspection,terminal,acceptance}.json`。原上游400响应正文已保存，不再猜测其原因。

本机6bc934e8只为已确认400生成中止增加单项失败分类（同时要求400、明确code和message前缀），保留raw不重试，继续独立项；其他400、401/429及配置/索引异常仍停止。17项测试、ruff/compile通过，局部同步`resume_content.py`至100，SHA `d7fe52508583b4ef8fa31c27c9f4734c540251c0f6f2b36c7bd172b9f5a60088`及远端编译通过。活动release/模型参数/生产提示词保持。

已先登记wake `4691994e-79c9-4c35-8aaf-227b9749c09a`，启动`sentrix-qwen38-content-resume2-20261125`，输出`content/resume-2`，回执`content-resume-2-launch.json`。跳过32保存、4失败单列，只处理16未做视觉＋953摘要；仍4并发、Flash/关思考128K/4096。completed_with_gaps退出1应按缺口核验，不能报全库完成。旧8e2f1652已处理，不重挂。

下一步按逐项success及原包核真实进度，退出前在飞成功可能未列progress；只补失败/缺失，保留已有成功和所有失败史。5部分观察、旧错误/截断影响、原失败图相关旧事件摘要、因果图与摘要同步仍待核。不得scope finalize、重启或另建Container；.119high建库与Oracle87.018756保持，QA/Judge/消融未启动，题库/线上分不改。两处AGENTS/T006已更新。

## 2026-11-25｜两张OCR输出截断，保留24项已写结果并接续独立项

wait `e9f66fff-ff27-49ca-8862-5fd3514491c4`运行76.196秒后因`Model output incomplete`失败，底层补齐脚本已终止、无在途请求。两图`asset_78a95b5d74d8`/`asset_816c96df9415`首轮视觉输出分别重复“杏仁豆腐”和“木瓜”并触4096上限，未写入观察；原始失败请求/响应保留。实际22条新视觉已保存（progress只列19，另3条为退出前已在飞完成），加原小样共24/52，全部success与当前逐列一致。955新摘要尚未进入批量阶段，仅原小样2/955完成。

只读核验`inspect_content_recovery.py`本机提交80758109后补完善于372458f1，已编译/ruff、传100核SHA `b8720de7dd8a4b548cbd3cb82022ab47bf221d8e8d0d6c0c500cb8e881995d6c`及远端运行通过。所有52源文件SHA保持。白名单外资产13356/视觉6989/观察13304/旧事件3369/文本29932逐列0改0缺。此前检测到22条旧事件文本向量变化，源码确认生产`IndexObservationText`同时写关联event的episodic投影；已逐项核metadata为本次合法观察，向量与其episodic完全相等、2048维，旧event正文保持。该关联向量范围明确纳入合法白名单，不能继续沿用仅955事件向量的旧比较口径。证据`content-full-alert-e9f66fff/{inspection,reviewed,acceptance,terminal}.json`，原检查结果保持。

新局部调度脚本`resume_content.py`372458f1/SHA `b289452eb286cd438ece21ec97c5da579e87c9f2b12f7f0f0f492f6c6069fbdc`，和原补齐脚本共13测试、ruff/compile通过，已传100并核SHA。只调整失败项调度，原生产提示词、模型、观察/摘要及索引逻辑不改。已有success逐列核对后跳过，已有未成功模型尝试记deferred不盲重试；新输出截断/格式等单项生成失败保留并继续独立项，摘要缺caption则记缺口；型号/思考偏移、HTTP、数据库/索引等意外异常仍停。完成但有缺口输出`completed_with_gaps`并退出1，仍须质量验收。

已先挂新wake `8e2f1652-888f-4d4e-9d8e-86237d061285`，启动`sentrix-qwen38-content-resume1-20261125`，回执`content-resume-1-launch.json`，远端输出`content/resume-1`。4并发、Flash/关思考128K/4096保持，只处理26未做视觉和953摘要；24已保存复用，2既有length保留待核。原小样两帧ad16dcecda08/042fdf27e328 OCR仍未恢复，已清空无依据文字，不能合称已修好。

接手读新精确日志和terminal/progress，按逐项success核真实写入（退出前在飞完成可能未列progress）；运行只读inspect重新核52/955去向、事实/索引/文件及关联向量白名单外保护，保留所有raw和失败史，只补失败/缺失。5部分观察、旧错误/超时/502与length内容影响、原失败图的旧事件摘要及因果图同步仍待收尾。保持8294PID4191434/8874PID2427495/网关2427487，不scope finalize、不另建Container/重启；.119high建库和Oracle87.018756保持，QA/Judge/消融均0。e9f66fff已处理，不重复挂。

## 2026-11-25｜内容小样纠正验收，接续剩余50视觉与953摘要

小样wait `14511dd3-1dec-4863-9bfc-a00c2f48ab58`退出0，写入、文本/词法和事件episodic索引通过；对原图核验发现两帧OCR仍编造菜单和长递增价格，内容未通过。只读定向OCR复核第一帧再次编造并触4096输出上限，第二帧未再请求；保留全部原始失败证据，停止重复OCR请求。

局部纠正脚本`settle_content_smoke.py`本机6e9652ab，8测试/ruff/compile通过，仅脚本同步100并核SHA `8495378d628a82bb018e8aac36090b5359bb58d9766dd79d2314d5662b9db0f4`。两帧`asset_ad16dcecda08`、`asset_042fdf27e328`的无依据OCR清空，状态`unrecovered_unsupported_text_removed`；第一caption只删“VIP SPECIAL”断言，第二成功caption保持。只重生成受影响`evt_45f85ad13474`，另一摘要保持。新增1次Flash/stop/关思考请求，603输入＋104输出；所有旧success/raw保留在`content/smoke-review-v1`。2.842秒完成，无服务重启、活动release改动或Qdrant新实例。

纠正后与`before-content.db`逐列比：资产13356/视觉6989全保持；排除两观察、两事件及其文本行后，观察13354/事件4322/文本31030均0改0缺。文件SHA与词法/文本/2048维事件向量通过。独立验收`content-settlement-acceptance.json`状态`accepted_limited_cleanup_ocr_unrecovered`，两OCR仍未恢复，不算完整内容验收。旧技术核验JSON的content_status为历史固定文案，新内容结论以此验收为准。

已先登记新wake `e9f66fff-ff27-49ca-8862-5fd3514491c4`，启动`sentrix-qwen38-content-full-20261125`，回执`content-full-launch.json`。沿用repair_content.py/6a391973/SHAe3345cf6及冻结52视觉/955场景清单，跳过已处理2视觉/2摘要，接续50视觉和953摘要，4并发、关思考128K/4096和原生产提示词。保留两OCR未恢复标记；原始模型请求/响应和成功结果可复用。登记状态waiting仅表示已派发，实际完成需终态证据核验。本轮不轮询模型，后续由wake接续。

接手先读新回执、精确wait日志与远端`repair-ee6594ae/content/full/{terminal,progress}.json`，核真实活动任务及52/955去向、各索引、白名单外逐列保护和事实质量；只补失败/缺失，不整批重复请求。另5部分观察、旧错误/超时/502及length影响、相关旧事件摘要、最终因果批次与更新同步仍待核。禁止全scope finalize、重启现役服务或另建Container；.119high建库及Oracle87.018756%保持，不启动QA/Judge/消融，不改题库/线上分。原14511dd3已处理，无需重挂。

## 2026-11-25｜259条结构恢复验收，启动内容补齐小样

最后15条wait `5b484335-59eb-4be9-af04-fc7d40bd5a07`正常完成，退出0、耗时44分51秒；259/259恢复视频及955帧的全部job阶段、原视频/analysis/696已有帧SHA与时间、场景和观察关联、视觉/文本向量及词法覆盖通过。533/533视频均有场景；3759照片/6742邮件/533视频源观察齐全。对恢复前备份逐列比较原资产12142、观察12401、事件3369、视觉5969、文本28171，0改0缺。验证脚本1a565df2/da7f37f6，本机compile/ruff、同步SHA417c4957及远端运行通过。证据`full-recovery-acceptance/{terminal,progress,final-inventory,verification}.json`。

三条代表查询的六检索通道均ok（视觉Qdrant、文本sqlite_exact、图谱sqlite_graph），首尾两条召回对应视频，中间一条未进入前20，保留实际结果，不作为100%召回。恢复共11228请求、11223成功、1视觉400、3因果429和1因果500；205次length为8token健康探测，1次为4096视觉生成。配置无漂移。WeMM服务曾于11/25 17:22:51 CST外部停止再启动，PID1824529→900038；本次只读核实其active，未操作该服务。8294PID4191434、8874PID2427495、网关2427487保持。

内容扫描发现56帧/照片caption为空：51条完全缺视觉语义，5条仍有部分观察，不能整条覆盖。另对asset_042fdf27e328原图目视，只有餐盘下的小字菜单，旧OCR长递增价序列无图像依据；只修其OCR并保留成功描述。冻结`content-plan.json`：51空语义＋1仅OCR修正，955新增场景待内容摘要；5条部分观察单列待核。结构恢复后新增一致性备份在100 `repair-ee6594ae/content/before-content.db`。

局部补齐脚本`repair_content.py`与7项测试本机提交6a391973：拒收length/错模型/思考偏移/占位摘要，保留逐调用原始请求/响应和失败；索引失败后复用已成功模型响应，不重复写摘要。视觉复用原观察器及enrich→文本强制索引→实体事实→词法链；OCR修正只换OCR字段。摘要复用原提示词和投影，仅955白名单新事件，另按现有修正同步协议刷新其episodic文本向量。全程不构造Container，不修改活动release或重启服务。7测试、ruff/compile通过，远端脚本SHAe3345cf67c394847a06dc4c9a7828b8f13b59e9ee687aba2481be24339b231fd及编译通过，冻结计划成功。

已先登记独立wake `14511dd3-1dec-4863-9bfc-a00c2f48ab58`，启动`sentrix-qwen38-content-smoke-20261125`。小样仅两问题帧和对应两事件，输出`repair-ee6594ae/content/smoke`；回执`content-smoke-launch.json`。模型/配置保持关思考128K/4096/最多4。小样成功需对图核新OCR、检查52白名单外记录保护、词法/文本和事件索引、文件SHA；通过后另挂wake接续`repair_content.py run`，复用小样结果，只补余下内容。当前尚未内容验收，不启动QA/Judge/消融。最终仍须核5部分观察、原错误/超时/视觉502落库影响、相关旧事件是否缺摘要，以及最终图谱因果批次与内容更新同步。不得调用全scope finalize覆盖旧成功摘要，.119 high建库和Oracle87.018756%保持。

## 2026-11-25｜第二次恢复告警已核，接续最后15条

终态wait `13ba3d55-7441-4371-8fdb-5251d13abc83`因一条新429退出，底层worker继续。已等实际视频`asset_797180d49f3c`到COMPLETED，并核244/259结构与全部阶段、0活动job、15未开始、原5类记录逐列0改0缺。533源视频观察齐全，目前15条尚无场景。该阶段累计526请求：522成功、3次429、1次500，配置偏移0；17次length按用途留待核，不将8token健康探测算内容失败。429/500来自MEMORY_GRAPH因果判定批次3/9/20/36，当前作业虽完成，因果图内容仍需最后核验，不能据结构验收全库。

只读诊断脚本6507ebda已本机compile/ruff、提交后同步验SHA455e6897bfad80fd73efd12f0ac56b2c2d0487e8baa46dc022bfb5f825718eed，远端运行通过并已push。新增按准确phase/job取证，未改产品代码、未重启8294；8294PID4191434及8874/网关和7保护单元保持。证据`resume1-alert-13ba3d55/{terminal,progress,model-request-alert,inventory,review,review-final,acceptance}.json`保留全部失败史；未取得上游错误正文，不推断具体限流原因。

已先登记独立wake `5b484335-59eb-4be9-af04-fc7d40bd5a07`，再启动`sentrix-qwen38-video-recovery-resume2-20261125`，输出`repair-ee6594ae/full-resume-2`。仍用6a470191/SHA7762e933脚本，逐条验证并跳过244已完成，只补15未做；关思考128K/4096/最多4、单视频worker和失败告警保持。启动回执`recovery-resume-2-launch.json`；首进度`resume2-first-progress.json`。

仍待完整533/955覆盖及真实检索验收；补空视觉asset_ad16dcecda08、对原图核asset_042fdf27e328、最小局部补955场景内容摘要，核历史请求失败/截断与最终因果图。不能用全scope finalize覆盖旧成功摘要，不能另建Container抢Qdrant，不启动QA/Judge/消融，不改题库/线上分。Oracle87.018756%保持。


## 2026-11-25｜需求002源码分析，收敛字段取证方案

用户要求先结合代码说明怎么修。完成本机d9241640主链审阅及6文件157项既有测试，纯函数小样复现类别尝试/销账与具体字段取得不同、OCR金额核验输入丢失、座位号等断言覆盖不足。普通模式文字需求可能不开放inspect；应用推理模式全工具已包含，不能混同模型high。报告与可复现脚本见产品项目`audit/20261125-agent-ablation-prep/需求002代码分析.md`及同目录JSON；真实模型请求0、相册写入0，真实题因果待核。

下一步先按新Flash代表/34候选轨迹确诊，通路修复收益单列，再在固定相册/预算/裁判下比较原策略、定向核图、回答前补证。补证复用现有绑定/内部核验/收尾循环，补字段与资产来源，最多一轮；新接口/策略尚未实现。不改活动建库，不启动QA/评分/消融。当前候选主79＋原4，旧60/20/953只留历史；详见产品项目统一计划。原两份用户修改与两份uv.lock保持。

## 2026-11-25｜恢复在第233条触发视觉400告警，核验后接续余26条

原full wait `8c184359-91d0-4f26-b568-287d514f60ca`运行10小时25分后因一条新视觉HTTP400退出，底层产品worker继续执行；本次只读确认该视频`asset_d16e0021b5e6`最终COMPLETED，全部阶段SUCCEEDED。原full记录232条，本次核实233/259条结构完整、0活动job、26条未建作业；源3759图/533视频/6742邮件观察均覆盖，26视频尚无场景。原资产12142、观察12401、事件3369、视觉/人脸5969、文本28171逐列比较备份，0缺失/0改写；233条已做视频原文件/analysis/已有派生文件SHA、帧时间与观察/SQLite向量覆盖通过。

恢复期间9871次完成请求中9870次200、1次400，配置偏移0；174次length包含不同输出预算/用途，不能全部当作内容失败。告警帧`asset_ad16dcecda08`在400后重试length，落库caption/OCR均空，必须局部补视觉内容；同视频`asset_042fdf27e328`的OCR长递增价序列需对原图核查后归因。HTTP400原始响应正文未被旧网关保存，现阶段不确定其具体原因；记录为真实请求失败，未写成配置错误或已经修复。

只读诊断脚本`inspect_recovery_alert.py`本机提交`19dfec39`，compile/ruff通过，远端SHA `161366db68f1c4b51549e921743d4392defa2393949bd277d0f65007d34c5f9a`及真实运行验收通过。未改产品业务模块、未重启；8294PID4191434、8874PID2427495、网关2427487及7保护进程保持。完整证据见产品项目`audit/20261125-qwen38-build-finalization/full-alert-8c184359/{terminal,progress,model-request-alert,inventory,review,acceptance}.json`。

已登记独立wake `13ba3d55-7441-4371-8fdb-5251d13abc83`后启动`sentrix-qwen38-video-recovery-resume1-20261125`，仍用原6a470191脚本/SHA7762e933，输出`repair-ee6594ae/full-resume-1`，验证并跳过233结构完整视频，只接续余26；旧full失败证据保留。receipt为`recovery-resume-1-launch.json`，新模型失败/配置偏移/30分钟阶段停滞仍会唤醒。模型关思考128K/4096/最多4、单视频worker保持。阶段结束后补空视觉内容和955场景内容摘要，核533覆盖、索引/真实检索及旧失败质量；不能调用重写整个scope的finalize。相册内容尚未验收，不启动QA/Judge/消融，Oracle87.018756%保持。


## 2026-11-25｜建库期间完成预算及看图本机准备

用户确认建库与本机调试并行；执行顺序更新为4代表题→固定60题预算/看图对照→原配置与优选配置全1013确认，替代旧先全量基线再子集顺序。预算/答题提示词可复用同一验收相册；关思考与high相册分别冻结，首轮固定S0。相册身份改变、建库方法改变需另组；两台硬件/并发/输出差异单列。

新增reasoning_max_steps，显式设置D与真实请求M独立，未设置继承M保持旧行为；runtime_configuration公开解析后的D。配置校验/快照/显式升级续跑和裸进程D/M/T/分类额度传递已补。视觉事实增加图片数、HTTP尝试/返回状态、requested/response_model、finish_reason和usage；不记录图片字节/密钥。预算拒绝保持异常传播，适配器记录不等同于线上持久化链路已验。未改提示词或建库内容。

294项本机回归通过（0失败/0跳过）；修正一条读字旧测试为后端注入result_set_id的现行契约。修改Ruff通过，test_suites.py原2项格式诊断与HEAD一致；diff检查通过。离线生成器deploy/photobench/20261125-agent-ablation-prep/prepare.py及测试已备；60题=36图/12视频/12邮件，覆盖14能力和9模态题型组合，含4指定代表，另20稳定性候选/953验证清单。只读旧Q4/Plus/豆包，不读本轮Flash/Oracle分；需求准确故障run绑定仍待补。

入口docs/refactor/2026-11-25-agent-budget-view-ablation-prep.md及产品项目audit/20261125-agent-ablation-prep/README.md。当前未部署/远端操作/外部模型请求，活动建库及原wake保持。下一步本机补逐题统计/V1候选，相册验收且目标空闲后按提交→同步核SHA→真实4题→锁定组配置执行。不限次数未实现。原release.py、旧limits-plan.md及两份uv.lock用户改动保留。

## 2026-11-25｜恢复小样验收，接续其余258条视频

小样asset_427c5b857233已COMPLETED，处理130.47秒：复用原2张文件，补1缺失帧，形成3场景/3观察，新增3视觉向量与9文本向量（含事件），3帧词法行41/37/39。原视频、analysis和已有图片SHA/时间保持；Qdrant真实搜索命中该视频，visual_ann/lexical/text_ann/graph均ok，其中text_ann使用sqlite_exact。逐列对比恢复前一致性备份：原资产12142、观察12401、事件3369、视觉/人脸向量5969、文本向量28171，0缺失/0改写。51次新请求均qwen3.8-flash/关思考/stop/无错，包含3次图像请求。

8294已按计划仅加载ee6594ae两模块并空闲重启一次，新PID4191434、NRestarts0；8874 PID2427495、网关2427487及7保护单元保持。SQLite备份已完成且quick_check=ok。独立复核脚本33dee179、完整证据smoke-acceptance.json；首样终态wake b3c7643c已处理，不重复执行。

已提交其余258条恢复，full wake 8c184359-91d0-4f26-b568-287d514f60ca，远端unit sentrix-qwen38-video-recovery-full-20261125。脚本6a470191已本机提交、健康专项3项/ruff通过，远端编译和SHA通过；原抽帧15项回归保持。脚本按259冻结清单检查，自动跳过已验收首样；每10秒只读阶段及新模型请求，新增失败/模型或思考配置偏移、30分钟阶段停滞会唤醒，底层worker不被监控强杀。不得重放deploy-smoke或在活动任务中重启8294；复用已有帧与处理结果。

仍待：全部视频场景与索引覆盖、955场景内容摘要、旧20次400/1超时/178次length及1视觉502落库影响。video-jobs当前只写场景占位摘要，不能据COMPLETED验收完整建库；等本次恢复终态后安全局部补摘要。现有/pipeline/finalize会总结scope全部事件，不能直接调用重做旧成功摘要。原模型/128K/4096/关思考/最多4模型并发、单视频worker保持；QA/Judge/消融均未启动。下一步先读recovery-full-launch.json和精确日志，再核真实活动job；只补缺失/失败。Oracle87.018756%保持。


## 2026-11-25｜原建库终态核验，开始局部视频恢复小样

原build于08:15:08完成，pipeline receipt已completed，qa_count/items均0；8874 active-work空，18138 active/inflight均0。3759照片、6742邮件、533视频源观察全覆盖，3759照片视觉向量齐全；533视频仍仅274有场景，259缺口保持，不能直接验收相册。恢复前观察12401、视觉/人脸向量5969、文本向量28171，快照见产品项目audit/20261125-qwen38-build-finalization/inventory-before.json。原网关累计10082成功、20次400和1次连接超时，178次length；内容完整性和具体失败落库仍待核。

恢复脚本ee536af5已本机提交，含抽帧业务回归共17项通过、ruff通过；远端脚本和冻结计划SHA一致，活动两模块原SHA与e6294735完全匹配。已登记并提交独立wake b3c7643c-b7d4-40c8-912c-6085d97b8a19，远端unit sentrix-qwen38-video-recovery-smoke-20261125。任务先确认空闲并做SQLite一致性备份，再仅覆盖ee6594ae两模块、重启8294一次，通过现有产品job恢复首条asset_427c5b857233（复用2帧，补1帧），暂未验收小样结果。8874/18138及7保护单元保持，模型配置不改。原fc462190已消费、健康cd5efb52已cancelled/进程退出，不重复登记。

接手读recovery-smoke-launch.json和精确wait日志、远端deployment.json及smoke/terminal.json。小样完整验收后，另挂wake运行同脚本run --output .../repair-ee6594ae/full，跳过已完成样本，仅补余下258视频。8294独占Qdrant，不另建Container；不盲重放deploy-smoke。保存原analysis、696已有图片/时间和成功记录；原库备份预定repair-ee6594ae/before-recovery/sentrix.db。恢复代码远端验收后push。QA/Judge/消融均未授权启动，Oracle已验收分数87.018756%保持。


## 2026-11-25｜259条视频只读验证验收

3655e653已终态验收：259/259通过，955张计划帧中696张已有文件SHA一致、259张缺失帧全部临时抽取成功，耗时24.946秒；0模型请求/0相册写入。原视频与analysis SHA、259 ID均一致。已冻结recovery-plans.json，保持696帧的原文件和原时间，仅259缺失帧用校正后的解码时间，场景边界/原选帧序号保留。新增真实SQLite的局部帧失败恢复回归，15专项通过，覆盖补观察/场景及再次执行0新增。

原pipeline receipt仍running，补做未启动；等原fc462190终态后才能同步必要修复并接续259视频。现有产品video-jobs可装载scene_windows.json+阶段input_hash复用计划，由持有Qdrant的8294进程处理；需先准备作业计划再resume，不能先POST reprocess立即调度，也不能另建Container抢同目录锁。默认1视频worker、模型上限4保持，不改全局并发。原fc462190和cd5efb52均已核waiting，不重复挂。原21请求错误未增长，length174待终态查影响。证据见产品项目audit/20261125-qwen38-build-finalization/{README.md,validation-acceptance.json,recovery-plans.json,recovery-tests.log}。


## 2026-11-25｜收尾告警已核，发现259条视频抽帧缺口

健康06d02671的30分钟无素材进展为finalizing阶段误报；55.19秒事件revision+23/成功模型请求+25。新监控bbc85601纳入真实事件落库和成功请求，健康wait cd5efb52/PID66376，原建库fc462190/PID2745保持。

实查533视频中259条无scene，日志均为ffmpeg抽帧失败；顶层虽processed，质量仍不完整。8条真实对照确认毫秒舍入和平均帧率估时两类问题，换真实帧显示时间后8/8可抽取。本机ee6594ae修规划时间及seek精度，14专项/ruff通过；cff8de49准备259条固定原选帧的只读验证，仅暂存远端独立repair目录/5文件SHA一致，未改活动release或重启服务。验证独立wake见产品项目audit/20261125-qwen38-build-finalization/validation-launch.json。原建库仍收尾，恢复写入须等终态，之后只补失败视频，不全量重建。20次400/1超时及输出触顶仍需核落库影响。Oracle87.018756%保持，QA/消融未启动。完整证据和恢复约束见该audit/README.md。


## 2026-11-25 03:26评分终态，03:36离线验收通过

Oracle独立评分1013/1013有效主分，归一化总分881.5/1013=87.018756%；0缺分/评分失败/数值辅助失败。数值88.61%、开放84.82%、列表91.01%；图片83.42%、视频94.00%、邮件91.60%，剔除列表后874题86.38%。列表直接给定目标证据ID，按真实答案文字评分，不能作为产品检索/附件交付成绩。数值18题主分/语义辅助分歧（12题0→1、6题1→0）保留原主分并另存清单。

逐题原答卷SHA、顶层GT/冻结协议/源码SHA、完整1013 UUID及CSV通过核验；离线重建1234次裁判请求并用已存原响应重放，分数全一致，新增HTTP请求0。实际裁判全部doubao-seed-2-1-lite-260915、stop；生成与裁判均0失败/截断/重试，无需补评。输入+输出合计生成1549161token（含思考324467）、裁判470137token；生成主任务3151.079秒、评分955.318秒。结果与复核见产品项目audit/20261125-qwen38-oracle/{RESULTS.md,scoring-acceptance.json,verify_results.py}。

本轮Oracle已验收结束。Sentrix相册最新本地快照3859/11034、4处理中、失败0；仍构建中，原fc462190终态wait及06d02671健康wait/PID90865保持，queue健康。未改线上成绩/题库或业务服务；建库自己的watcher2745仍在，未重复登记。接手等原建库回调并验收；正式Sentrix答题和消融尚未启动。以下启动记录为历史，不重放。

## 2026-11-25｜Oracle生成验收与独立评分

1013题生成已全验收，0失败/截断/重试，思考324467/输出343034token；最高单题40322token。独立评分6cd7ad59复用生产JudgeRunner和列表Jaccard，原豆包协议/当前GT固定。缺socksio导致首小样初始化失败、未发请求，已补依赖并复测三题通过；完整评分2并发已启动、复用3份，wake51569dbf/健康06d02671。原建库fc462190保持，无业务发布重启。终态核验、逐分复算及失败恢复接产品项目audit/20261125-qwen38-oracle/README.md。

2026-11-25补充：用户授权长任务异常修复/复测；独立Python健康监控05ce601b已启动，wait2538d376，原两终态wait保持。失败/状态10分钟不更新/完成进度30分钟不变提前wake，先核实再处置，保留成功结果。细节及精确PID见产品项目Oracle audit。

## 2026-11-25｜独立Qwen3.8 Flash Oracle

用户指定单组开启思考high、输出64K。新增scripts/benchmarks/qwen38_oracle.py，复用官方ef4e5dff的raw标准证据与原提示词，传enable_thinking=true/reasoning_effort=high/max_completion_tokens=65536；官方正文确认high映射xhigh、合计预算含思考和答案。完整1013证据覆盖/971媒体SHA已验，9题模态×题型小样全部成功且有思考、无截断；参考答案排除及临时帧清理通过。全量2并发、复用9题，只新增1004请求。活动Sentrix建库仍关思考/4并发，服务不改。评分沿用冻结豆包协议，生成终态后独立评分，尚无Oracle分数。全量任务/wake状态、结果与接手入口见产品项目audit/20261125-qwen38-oracle/README.md；方法详见docs/refactor/2026-11-25-qwen38-oracle.md。

## 2026-11-24｜诊断汇总重复修复并静态上线

重复标识错误由11/12 01:44的87f73054引入：诊断汇总与错误分析采用相同run/profile/batch key，React更新时遗留面板。41dfa5b5为两组件key加入各自前缀，新增build轮询/切任务/切评分批次回归；旧代码复现1→2份，修复后15项及TypeScript/构建通过。8872/8874已仅静态更新，HTTP三文件SHA及8保护单元PID保持，后端56ea57aa未重启。浏览器原6份，刷新后切任务/切回/轮询均1份，Flash媒体167→170/11034、失败0且继续运行。旧页面需刷新。修复已本机提交，发布脚本已消费不可重放；新前端41dfa5b5取代61e4f1ee静态版本，原数据/分数/GT保持。证据：产品项目audit/20261124-diagnostics-identity/README.md及published.json。


## 2026-11-24｜ATM导出筛选量表修复

2026-11-24，ATM导出筛选量表显示修复61e4f1ee已本机提交并静态发布1008872/8874。已核真实逻辑：profile_state保留ATM judge.score原分/max_score=1；judge_bucket_for_summary内部将零分/中间分/满分分为0/1/2组，未将导出原分改成2分。旧RunDetail给scoreChoices传入不含count的临时summary，函数返回开放式0/1/2旧标签，导致ATM界面误标。

现ATM下拉为“ATM-Bench QS（0–1）”，三组“零分（0）／部分得分（0<QS<1）／满分（1）”；开放式保持0/1/2。移除重复“导出轨迹”标签，字段简化为“评分标准／得分”。分组接口值保持0/1/2，满分组仍传scores=2；这是组编号，导出judge.score/max_score保持真实量表。选择的标准与批次随两种导出URL传递。

后端115项通过，新增6组ATM连续分0/.25/.5/.75/1与开放式0/1/2导出测试，核轨迹/SFT、普通/流式合同、小数原分、满分、选定批次及源数据不变；前端50项通过，包含标签切换、分组回传、两导出所选标准/批次URL。TypeScript与生产构建通过，原大chunk提示保留。

本次仅更新共享web-dist构建产物，HTML最后原子替换，旧hash资源保留；两HTTP端三文件SHA一致，浏览器已打开原Q4真实任务核验ATM标签。发布目录`/home/realmagic/xy/deploy/20261124-export-score-scale/61e4f1ee`。服务PID全部保持、无重启、无Agent/Judge/正式测评，后端仍56ea57aa+100-main-merge。后续维护需区分该后端基线与本次前端61e4f1ee产物，不按旧release/web/src副本推断线上界面。原评分/GT/历史不变。证据见产品项目`audit/20261124-export-score-scale/README.md`，publish已消费不可重放。

## 2026-11-24 17:25｜100目录统一整理并验收

2026-11-24 17:25，100目录整理验收通过。稳定总根为`/home/realmagic/xy/benchmarks/`，下分`atm-bench/`与`photobench/`；ATM顶层去日期，实验按releases/operations/state/scripts/logs/artifacts/cache分类，8872结果在`atm-bench/results/`，8874结果在`atm-bench/results-cloud/`。8294当前库在`atm-bench/instances/doubao/product-data/`，旧云端完整环境在`instances/doubao-legacy/`；源题包在`datasets/sources/`，PhotoBench原8191/8772实例在`photobench/instances/default/`。用户根20份日志/脚本归`/home/realmagic/maintenance/`，旧部署归`xy/archive/deploy/`。旧绝对路径保留符号链接/隐藏映射，禁止删除；文档中的维护路径已更新，冻结原始证据仍保留原文。

142563份迁移前文件身份中142547完全不变，16项为已记录配置/日志/运行态变化，无未解释差异；云端环境与11088份源题包跨分区逐文件checksum无差异，38份split-commit当前SHA已记录且原inode/大小/mtime保持（无迁移前SHA，不能声称双SHA比较）。default原68个散落文件完成分类。三产品live健康、三测评空闲；8872/8874仍56ea57aa+100-main-merge，349源码及三份线上静态SHA一致，业务代码未改。历史评分/GT/答卷保持，不启动正式Agent/Judge/补跑。

迁移云端环境时停启8294/8874及两网关。8294因原已停服的WeMM8102无法通过启动校验，曾自动重启34次；已恢复既有WeMM（PID1824529，GPU0约5.6GiB）并恢复8294（PID1825089，NRestarts稳定34）。仅执行服务启动/健康合成探测。8874PID1815881；8291/8872/8191/8772、8100主模型与网卡记录进程PID保持，未停其他GPU任务。豆包全部turn终态计数与迁移前相同，无自动任务。以上取代历史“嵌入停服/资源待定”和旧PID描述；原三题已取消，不自动恢复。

目录约定见代码树`docs/runbooks/server100-directory-layout.md`；完整迁移与验收见产品项目`audit/20261124-server100-directory-layout/README.md`。服务器`xy/README.md`及两套数据README已部署。工具apply/finish已消费，不重放；后续新建内容使用稳定路径。本次只归类保存，不删除历史数据以回收空间；/home可用27G，根分区可用49G。

## 2026-11-24 17:00｜100两测评服务最新main核验通过

Mac fetch及ls-remote确认团队main8c209ebc；开发分支56ea57aa已包含它并另有8提交，已有Agent耗时/历史轻读/检查点复用等修改保持。1008872/8874均已运行main-56ea57aa/apps/photobench/src，PID1750481/1750479，16:40:14启动；349源码与本机提交逐SHA相同，前端HTML/JS/CSS在本机dist、远端web-dist和两HTTP端口完全一致。在线版本56ea57aa+100-main-merge、均active/无活动工作、NRestarts0。

本次远端全程只读，无需重复合并、同步、重启或服务器GitHub认证。关联8291/8294产品仍为独立的psh-formal-f75c105/context-three-v1部署，本结论仅针对两测评服务。原两份本机修改及两份未跟踪uv.lock保持。证据：产品项目audit/20261124-100-main-version-check/{README.md,verification.json,source-sha256.json,units.txt}。现役测评版本以此取代下文历史PID/目录；实验分数/历史和后续授权范围仍按产品项目T006记录。

## 2026-11-20 10:45｜修复Sentrix前端31项测试失败

用户侧聊明确授权修复既有31项失败，并提交、push及更新原main PR #43。起点1a56385工作树干净；本机复现158通过/31失败。逐项根因与当前源码依据保存在产品项目audit/20261120-product-web-tests/failure-inventory.json。缺认证/上传Provider与matchMedia的测试已补齐运行上下文；导航与路由按现行六入口/七路由检查，旧相册切换/命令/QA入口保持隐藏；过程卡片、媒体标签和预览按当前界面核验。

时间线测试先读日历索引，展开月份/日期才取当天事件，检查重复展开缓存、服务端地点筛选和事件深链滚动高亮；BrowserRouter与window共享真实地址，关闭详情只删event、保留date和其他参数。补索引/单日读取失败重试。历史对话核消息和交付照片替换、缩略图点击preview，未展开不读轨迹；语音普通模式传false，新增推理开关传true验证。保留原功能断言的业务目标，没有skip或删除测试文件。

补上下文后发现首页在缺Fullscreen API时调用未定义的exitFullscreen，运行代码仅将该方法按可选能力调用；空/有数据首页冒烟均覆盖该环境。最终Sentrix前端191项/44文件通过、0失败/0跳过，较基线新增2项；TypeScript和生产构建通过，lint 0错误/45警告，diff检查通过。中途夹具类型缺字段、缩略图断言仍找文件名的失败均已修正，日志保留；没有把它们列为最终通过证据。

本轮main仍42a1c58，无待合入提交；只修改本机源码及Git交付，不访问100、不部署/重启、不调用模型或写测评数据。100候选仍为旧99306be，不包含本次修复或main合并；原空闲监控及实验监控不动。提交/push/PR最终回执以该审计delivery.json和pr-final.json为准；继续原PR，不合并PR。另一主开发树四份未提交改动未触碰。

## 2026-11-20｜合入最新main并处理四处冲突

用户要求把main新提交重新合入当前PR。拉取确认main为42a1c58，新增#41导入三阶段与#42关键帧时间命中/QA代表帧。以merge保留双方历史；冲突涉及run_execution/service字段透传、QaItemCard及测试、ImportsPage。保留邮件字段/导入入口、统一图视频邮件GT去重、节点轻读与耗时；代表帧接入现有UnifiedMedia，按标注时间定位视频且保留未交付标记。关键帧面板沿main移至运行详情，测试对应验证独立且只显示一份。修正上游新代码的变量类型冲突、标注时间类型及格式；没有改评分口径或运行预算。

合并后PhotoBench后端1727项通过；后续关键帧45项通过。前端855项/71文件通过；Sentrix导入5项通过，两端TypeScript/生产构建通过。Sentrix全前端158通过/31失败，31个失败名称与合并前59a8784归档完全一致。PhotoBench mypy仍10个既有错误，新增关键帧类型错误已清；改动Python ruff/格式、分层11契约、模块地图、check-docs通过。大chunk与原lint警告保留，未声称全仓CI全绿。

本轮只做源码合并、验证与推送，不重启100服务或启动模型。原候选仍为99306be，未包含本次main改动；原两个空闲wake/监控保留，回调需先核当前代码/候选版本及真正空闲再决定局部上线。主开发树四份原有改动需SHA保持。记录与回执：产品项目audit/20261120-main-sync。


## 2026-11-20｜Agent时延统一到本次执行范围

修复首次运行/整批重跑、续跑/失败题补做、单题重测、仅补裁判评分的计时。吞吐分母取本次实际结束题数，失败执行计入、未开始取消题排除；主平均时间同范围，继承答卷的全体平均另列。新运行记录实际阶段墙钟及Agent全空闲时的裁判积压等待，最后Agent结束即冻结计时。列表与详情、格式3及旧快照读取投影同步更新，前端保留明确null。历史没有裁判等待记录时注明无法扣除。

本机后端全量1735项、前端857项及TS/构建通过；新增旧快照回归后相关96项通过。Q4真实1013答卷中本次34题/继承979题，吞吐126.481秒、单题425.497秒。源答卷/评分保持。说明docs/refactor/2026-11-20-agent-latency-scope.md；本次发布脚本deploy/photobench/20261120-agent-latency/release.py仅允许空闲8872启用，8874活动豆包保持。遵循本地commit→100候选及轻验证→push，部署回执见产品项目audit/20261120-agent-latency-fix。

首个100候选上线发现启动扫描触发历史计时重算，旧非格式3快照加载大轨迹导致启动慢，已恢复原8872。现修复启动恢复只读状态；旧格式列表时延留空并提示打开详情重算，格式3列表仍按轻字段重算。补充快照/格式3/旧缓存三类不加载历史轨迹的启动回归。再次发布使用新候选和新回执，不重放首个activate。

最终ed268c61已在1008872上线，PID1290283；270项远端专项、15历史状态只读扫描0.267秒、线上34题/979继承范围、1012有效分及静态SHA均通过。原配置/结果manifest及9保护服务PID与首轮发布前一致。8874豆包d52ecf仍运行，PID351297保持旧版本，本次只将独立候选备妥；需待空闲另行发布，不重放本次脚本。随后按用户顺序push开发分支；最终交付见产品项目audit/20261120-agent-latency-fix/delivery.json。

## 2026-11-20｜聊天历史、节点耗时与格式3分析修复

本轮修复历史聊天选择后被型号发现回调重置、会话读取反复扫描相册和整段轨迹的问题。HTTP会话轻读先返回消息及已存答案，回合详情按需生成独立格式3缓存；按引用ID补媒体，旧长回答完整返回。历史续接保留session与已存模型配置，测评占用时仍可查看历史。活动回合轨迹提供手动刷新，关闭轨迹不持续重取。

节点耗时改为按需读取同轮模型metrics及唯一关联工具，保留已有工具检索分量与内部模型观测。未存独立loop墙钟时显示调用累计，提示并行时长可能重叠；歧义绑定和工具耗时缺失不造合计。未增加产品侧loop墙钟埋点。

追加修复格式3详情200但analysis404、其他测评运行导致历史规则分析排队。格式3固定修订提取规则事实，跳过输入输出正文，原题与GT指纹保持；证据/显式AI只读选中题有界片段。规则可与另一测评并行，排队AI不阻塞后续规则；已运行且暂停的AI仍占唯一worker。分析状态失败显示错误及重试。原答卷、评分及失败史不写回。

本机最终后端1725项、前端852项通过；此前复查一项1秒并发读取断言超时，单独及全量重跑均通过，失败日志保留。mypy10错、ruff2错和可达性1+3项已用起点HEAD归档复现；改动文件ruff、架构11契约、模块地图与check-docs通过。不能写全仓CI全绿。上游9170e6a只改README标题，交付时合入保留。

100只读核8872/8874精确worker均running；对应PID1405124/351297，原监控不变，可用内存约66GiB、/home3.4GiB。代码e7682d8及合上游README的99306be已提交；100独立候选chat-trace-analysis-99306be2共167文件SHA一致，未激活。真实Qwen0bbacb的1013题规则投影/聚合10.738秒完成，派生输入157029129字节临时流式处理后删除，原manifest保持；节点耗时读取通过。已注册本线程空闲上线wake：8872为8175bf15-afeb-4e26-9905-a0ceb871f50c，8874为1942be94-c26a-4ca5-9f3f-ac26da4f8f1a；只读watch_idle已启动（PID16371/16372），首轮精确探测均成功且两测评仍活动；连续3次真正空闲才唤醒，超时/异常清零，3次失败或进程/任务漂移也唤醒审查。回调必须再次核真正空闲，仅切对应测评的后端和静态文件，不重启产品。不能把候选验收称线上生效。审计入口产品项目audit/20261120-chat-trace-analysis；只读候选验收脚本deploy/photobench/20261120-chat-trace-analysis/inspect_candidate.py。本轮已push并更新原main PR #43，仍OPEN且未合并；主开发树快进后四份原改动SHA保持。不得重放旧发布/恢复脚本，不改8772/8191/153或运行预算。


## 2026-11-20 09:06｜README补齐推理模式与psh配置

用户要求README清楚说明推理模式，以及不提交Git的psh部署配置，按lieflat-less-ai-tone规范核稿。保留原有README，新增配置入口、local/cloud区别、Qwen采样预设与角色JSON字段；说明环境文件需显式加载、PhotoBench连接优先级、独立配置目录所需模板及生效核验。推理部分写明100模型/600工具（搜索100、其他500）、重试/收尾共享计数、3600秒墙钟与3660秒等待，区分Agent推理与原生thinking，标明普通及推理上下文来源。实际本机配置和密钥保持忽略。

文档门禁发现既有request_budget漏模块登记和5条依赖边、PhotoBench懒加载及DELETE接口漏OpenAPI导出，已补齐两份文档；未改运行代码。当前源码路径显式加入PYTHONPATH后，完整check-docs通过，避免本机共享虚拟环境读取其他旧工作树。README新增链接/命令语法、模板采样/四项上限、cloud角色JSON及独立PhotoBench目录离线加载、Git忽略规则均通过；初次离线夹具缺少两份必需模板的失败已纠正，未涉及运行服务。审计readme-config-validation.txt、readme-docs-check.txt与validate_readme.py，原README正文逐字保持。本次继续原PR #43，不部署或重启，主开发树四份无关改动继续按SHA保护。

## 2026-11-20 08:48｜集成推送并向main提交PR

用户授权核工作区并push、提交main PR。[PR #43](https://github.com/ysh12304124/sentrix-home-web-2.0/pull/43)由feature/photobench-evaluation指向main，未合并。创建时远端HEAD dfe0a88，相对main有202提交/465文件，范围包括邮件与混合来源测评、有限推理预算100/600/100/500、格式3增量检查点与节点/正文懒加载、轨迹与邮件UI、交互重测、对话删除、媒体共享及处理回执恢复。PR说明保留历史慢写/OOM尚未证明消除及实验未完成的边界。

08:44精确只读探针：Q4 3556c7 running、852/1013；豆包d52ecf running、155/1013，worker与型号匹配，豆包进程/库/预算匹配。可用内存约68GiB、/home约4.1GiB；原watcher6536/79813保持。未重启或部署服务、重跑题目或迁移数据。本轮后端专项192通过，测评前端33通过，生产构建通过并有大chunk警告；非.patch文件diff检查通过，旧部署patch上下文空行保持。本轮未跑全仓回归。

当前树原仅有未跟踪audit/20261119-trace-viewer-ui，3.2MiB旧验证产物已整体移入产品项目audit/20261120-main-pr/retained-workspace-audit保留，未提交原始产物。主开发树原两份修改及两份uv.lock SHA保持，禁止加入本PR。审计含两精确probe、测试/构建日志、PR正文和回执。后续继续原监控与终态验收，不因PR切换活动后端。

## 2026-11-20 02:08｜豆包历史媒体副本验收并启动独立1013题

准备171603于01:53:46正常完成，bb58891d终态已处理。285bb73新只读验收确认原库14表指纹完全一致；6330媒体资产/5519观察/18254视觉向量保持；6742邮件原文、词法及semantic/episodic向量各6742全覆盖。新版地址补6330资产，标准后处理无失败，图146027节点/333897边。原媒体VLM不重跑，旧视频抽帧覆盖保留，报告标“历史豆包媒体记忆复用+新版邮件增量”。

8294/8874真实空闲后单次切换，实际PID351254/351297，数据根doubao-reuse-49f347c/product-data，主模型18107实际doubao-seed-2.1-lite、普通与推理上下文16384。进程目录保持conversation-delete-9363d4b-v2/product与wait-chat-950b2be/evaluation；运行连接、systemd最终环境文件与静态Environment同步，预算100/600/100/500、QA4/3660、冻结ATM v5/Judge和reasoning/graph保持。8保护服务PID及Qwen0bbacb manifest指纹不变。首次验收错把SQLite短连接必须留在/proc/fd作条件，已停止在切换后；686ed9d仅补只读accept-activation，用在线6742新邮件及实际环境验库，没有重复切换或重启。

新wake79d22271-9818-4c64-8b62-42ae61b28032先注册，02:06:24独立reuse run `20261120-020624-2026.11.17-atm-sources-addresses-current-d52ecf`启动；继承答卷0，scope仍为独立库中的PhotoBench-20261112-174516-atm-bench-media-current。精确watcher79813已核qa_eval、4个实际产品turn、型号/预算/16K与数据库一致。监控终态、精确worker、进程/库/预算漂移、磁盘<1.5GiB、可用内存<4GiB、单服务RSS>24GiB、连续3次探测失败及两小时无QA/turn进度；只唤醒审查，不自动重启。Q4 3556c7最新590/1013、worker/型号正常，fd46ad08/watcher6536保持；原18隔离及活动后端不动。

新脚本accept_prepared/activate_run/probe_run/watch_run已先本机语法/差异检查并提交285bb73/033b5de/686ed9d/5231242，再传100核SHA、执行实际验收。300秒等待已生效，但未证明原211秒慢写或OOM根因消除。/home约5.2GiB，终态导出须流式避免重复大文件。入口产品项目audit/20261120-doubao-media-reuse/{README.md,delivery.json,watchers.json,doubao-latest.json}及主实验state/checkpoint-watchers。activate/accept-activation/formal launch均已消费，禁止重放；终态核1013去向、冻结ATM分与真实失败，再验在线trace/SFT两完整流式导出，最后三模型比较。不启动Hard/16题包，不改8772/8191/153或其他服务器。


## 2026-11-20 01:30｜Qwen终态已验收，8874两修复上线，豆包准备复用旧媒体

Qwen0bbacb 1013唯一QA、1012答卷/有效ATM分、1真实995f8ba1模型失败。四份现成答卷仅Judge补评4/4完成、0失败，原1008回执及所有答卷指纹保持；有效均值65.884562%，失败未补0，total_score为空。17新attempt、996原答卷、1010seed答卷/1005回执及源manifest均保持。固定版本完整在线trace44,902,276字节/SFT1,009,589,070字节SHA验收通过，未落大正文。fe870c77与score_four.py accept已消费。

950b2be已局部上线8874/PID71956，实际app-dir为wait-chat-950b2be/evaluation/apps/photobench/src；有效300秒、线上静态文件及真实浏览器静默恢复/主动打开通过，只重启8874，保护PID/结果manifest保持。本机ChatView7项、长运行专项及构建通过。延长等待没有消除原211秒慢写或OOM的证明。

新授权取代旧豆包full从零方案：历史3759图/533视频的像素/方向和音画载荷全部匹配，拍摄时间/GPS也匹配；旧WeMM2048配置可复用。6742邮件与新包原文全匹配。使用独立SQLite副本保留原库基线，同历史scope补地址/词法索引和邮件/文本嵌入，标准后处理后再正式1013题reuse新run；保留旧视频抽帧，报告写“历史豆包媒体记忆复用+新版邮件增量”。准备脚本49f347c及watcher已本机验证提交、同步100校SHA/只读preflight通过；01:30:56先wake bb58891d-dbfe-43d3-aa33-8838659f7ce4再单次launch，worker171603与watcher69971存活，当前阶段snapshot。副本创建后/home约6.5GiB；正式Agent尚未启动。回调先验副本与6742邮件/索引/后处理、原基线，再空闲切换并另挂正式QA wake。不重放本轮launch或旧脚本。Q4最新572题原fd46ad08/6536继续，不切活动后端。当前入口产品项目audit/20261120-doubao-media-reuse及主实验state/checkpoint-watchers。

## 2026-11-20｜侧聊修复检查点等待和聊天自动弹窗，豆包改为复用媒体记忆

用户明确要求先改代码提交，并将以下授权交主线程：检查点写入等待由180秒改300秒；进入“聊天对话”页不能自动打开“聊天对话与执行轨迹”；两项上线验收后再进行豆包测评。侧聊仅本地修改、验证与提交，未重启服务或启动测评。

`run_execution/state.py`默认值已改300，保留`PHOTOBENCH_PERSIST_TIMEOUT_SECONDS`覆盖；等待仍只确认成功提交的修订，不吞写入错误或虚报成功。启动新进程才读取默认值，主线程部署时需检查环境是否仍显式覆盖180。此前线上copy0.392秒/write211.568秒证明有写入超过180秒；本次调等待值，未将慢写或OOM根因宣称解决。

聊天页原先自动恢复localStorage记住的会话时调用`select`，连带打开弹窗。新增静默选择参数，仅初始化恢复传false；主动点会话、打开按钮和发送行为保持。回归覆盖ready/running会话的首次进入与重新挂载不弹窗、主动点击打开及删除行为。ChatView 7项通过；长运行后端专项通过；默认300及显式覆盖42独立进程核验通过；TypeScript/Vite构建通过。

豆包的新授权取代先前“每模型从零full新记忆”的后续要求：复用旧scope `PhotoBench-20261112-174516-atm-bench-media-current`中3759图/533视频已处理结果，补6742封邮件后完成本轮1013题答题、冻结ATM评分及trace/SFT两导出。历史run `20261113-035053-atm-bench-media-current-e13149`；核验依据产品项目`audit/20261113-cloud-text-index-repair/README.md`。执行前确认旧库仍在、媒体哈希和嵌入配置一致；独立副本/目标scope保留原基线，复用相关资产及记忆关联，补地址元数据和必要索引，刷新记忆图及相关后处理。保留旧视频抽帧覆盖范围并在实验报告标记“历史豆包媒体记忆复用+新版邮件增量”，不标成新版从零构建。

主线程继续掌握发布和运行安排，避免与现役Q4、Qwen补评分冲突；确认两项修复线上生效后才启动真实豆包。侧聊已先发两次需求提醒，提交完成后补发提交号与完整接手信息。

## 2026-11-20 01:00｜Qwen 17题终态已核，仅补四份现成答卷评分

0bbacb终态1013题：1012执行完成、1个新995f8ba1 model_error，1008有效ATM分，四份现成答卷缺Judge。17个授权attempt均有独立产品回合：5正常交卷/7有缺口/4步骤上限/1模型错误；状态不代替正确性。996原继承答卷、1010seed答卷和1005评分回执逐项保持，源0e3686原1013项/1011有效分及170bf7 manifest SHA不变。保留新模型失败，不自动重跑或补0。

先新wake fe870c77-445f-47b9-8245-55f820457144，再仅Judge四题同冻结批次，辅助scoring-5432bc9e56bf4fa0bc19ad0d3d8a0f4a，watcher60461已精确核running/worker_alive。原1008分/全部答卷指纹已记；下一步score_four.py accept单次验四分与保持性，再验完整在线trace/SFT两导出，通过后才先wake启8874真实豆包full新scope。当前豆包未启动。

本轮未重启服务，8874实际conversation-delete-9363d4b-v2；Q4 3556c7已563题、worker/型号正常，原fd46ad08/6536保持。预算100/600/100/500、QA4/3660及18隔离保持。/home约11.2GiB，导出应流式验收。脚本先本机ruff/语法检查与commit后同步SHA，终态检查和精确补评启动已过。现行入口产品项目audit/20261120-qwen-terminal及主实验state/checkpoint-watchers，旧回调6f788501已处理；本轮inspect/launch不可重放。没有证明原211秒持久化或未来OOM已彻底消除。


## 2026-11-20｜对话删除已上线8294/8874

9363d4b沿产品已有DELETE加事务内活动回合检查，测评新增DELETE并联动删除产品/本地session；两端列表直接显示删除和二次确认，活动会话409。仅删对应消息/轨迹，资产及测评run/答卷/分保留。本机后端137+1、前端16+3和两端构建通过；100候选产品48/测评89通过。8294/8874空闲后单次切换，PID4104799/4104804，实际目录conversation-delete-9363d4b-v2/{product/apps/api/src,evaluation/apps/photobench/src}。8保护单元PID及原结果manifest保持，29文件/两端在线静态SHA一致；独立空会话DELETE204/GET404、不存在DELETE404，旧会话/消息/回合不变，模型新增0。8874页面删除入口可见。

第一stage因4份更早测试文件基线差异在intent前停止，生产源码全匹配；审查后新v2目录发布。首个验收GET误写由d0e0a49改显式POST，仅操作新空测试会话，正式功能未再变。审计产品项目audit/20261120-conversation-delete，所有已消费stage/activate/verify不可重放。8872/Q4活动期未切新删除功能，后续对应产品/测评真实空闲再发布；Q4原fd46ad08监控保持。Qwen0bbacb已终态，17题比较/补评分/两导出验收仍待原实验后续，不启动豆包。

## 2026-11-20｜对话删除实现与发布准备

用户要求Sentrix与测评聊天均可删除。沿用产品DELETE接口，补产品事务内活动回合检查与创建回合时会话状态检查；测评新增DELETE /api/v1/chat/sessions/{id}，先删对应产品会话再删本地session。产品404可清理本地，409或其他失败保留本地；两端列表提供直接删除、二次确认与进行中状态。仅删目标会话消息/轨迹，不改资产、测评run、已存答卷/分数。

本机后端137项与turn executor 1项通过，前端两端专项及构建核验；本地浏览器两端删除确认与列表移除已核，仅使用mock会话。全仓既有Panel测试/mypy问题另列审计，不扩大范围。发布脚本deploy/photobench/20261120-conversation-delete/release.py限定8294/8874，两者当前空闲，Qwen0bbacb已终态；8872/Q4仍活动，保持其PID/目录/静态根。提交后同步100候选校SHA并测试，再单次启用，线上仅创建无模型调用的空会话验证后删除。发布回执见产品项目audit/20261120-conversation-delete；原恢复脚本不重放，Qwen完整终态验收与豆包后续另续。

## 2026-11-20 00:00｜Qwen写入中断恢复，8874新后端生效

旧170bf7在1007项因180秒持久化等待失败；日志copy0.392秒/write211.568秒，原211秒内部耗时尚未唯一复现。候选4df9302独立真实1007项cProfile写91.36秒，源manifest/分数保持。8874测评及产品完全空闲后切至trace-viewer-ui-4df9302实际目录，PID3854102/四源码SHA确认，6保护PID保持；8872活动中仍旧后端。

3份已完成产品回合以GET找回，答案SHA/终止原因一致，无Agent重跑。新seed1010项写15.52秒，新run0bbacb仅执行3题；wake6f788501-6e9a-4869-8e82-847de43c447c先登记、watcher41342精确监控。实际核1010继承答卷/1005既有回执不变，源0e3686原1013项/1011有效分与170bf7历史保持；新995f8ba1 model_error仍失败，不自动重试或补0。三新回合真实预算100/600/100/500，QA4/3660、冻结ATM/Judge不变。

8874在线核心31.9ms且无process_diagnostics，首题25模型/16工具及1024字符节点正文可读；新run首快照write11.247s。00:00测评RSS约739MiB，系统可用约64.5GiB，swap满，/home约12GiB。Q4 3556c7最近532题、worker/型号正常，fd46ad08/6536保持。该实测不保证消除全部OOM/超时。

接手入口改为产品项目audit/20261119-qwen-anomaly17-persist/{README.md,delivery.json,watchers.json}及主实验state/checkpoint-watchers。终态比对17个新旧attempt、1013去向与四份补Judge后最终评分，验完整在线trace/SFT两导出后才先新wake接8874豆包full新scope。本轮activate/recover/resume已消费，禁止重放；Q4原18隔离保持，不改8772/8191/153/其他服务器。

## 2026-11-19｜测评查看界面已静态发布，后端候选待空闲

按最新要求恢复原左右节点/四详情页签并保持分页与正文分段，邮件压为单行按需原文，删会话标识块，预算改小字。普通单题移除process_diagnostics显示与默认后端读取；独立分析和导出保留。格式3空投影不再显示假0，缺耗时不画伪“其他”占比。真实源0e3686第1题25模型/16工具、83.0s/178.3s已核。

真实浏览器又定位继承节点的ObjectRef二次编码问题：写端保留引用类型，旧目录按fields识别内部引用，前端沿同版本source_path读取原文；原始数据和manifest不改。本机160后端通过，全前端840通过/1失败在HEAD190925d复现；构建/lint/ruff通过。详见docs/refactor/2026-11-19-trace-viewer-lazy-ui.md。

4df9302已先本机提交，再同步100核源码SHA、160项通过、真实1013存档只读验收，最后仅静态发布两端；7保护PID保持，3556c7/170bf7继续，原fd46ad08/ddd6b98e两个watcher存活。真实411节点按需仅读摘要及三段正文，峰值RSS69888KiB，原manifest未变。8874输入/输出/指标、390px窄屏及8872节点四页签已核。后端候选trace-viewer-ui-4df9302/evaluation尚未激活，普通单题不读process_diagnostics/旧引用修复等须空闲后切换。主实验state/checkpoint-watchers及Qwen审计已加候选接手入口。

线上历史0e3686列表一次18.97秒超前端10秒；独立候选和旧代码均0.77秒，活动run查看正常，并发现场原因未唯一定位，未宣称修复。脚本deploy/photobench/20261119-trace-viewer-ui的stage及publish-static已消费，禁止重放；新后端激活须先核真实systemd启动覆盖及对应测评/产品空闲，核cmdline/SHA与在线轻详情，再原监控验收。本轮未新增Agent/Judge、不改scope/分/失败史。审计在产品项目audit/20261119-trace-viewer-ui。

## 2026-11-19 22:18｜六补评分验收，17题独立新attempt已运行

六题Judge 6/6完成、失败0；accept_scoring.py实际核1011有效分、1005原有效回执SHA逐项保持，两原执行失败状态保持。补评分wait75fbfd92已处理。源0e3686原1013项/1011有效分及17异常答卷完整保留。

3739235单次seed/resume已消费：新run170bf7（完整ID见主实验state）继承996题，只执行授权17异常；新wake ddd6b98e-7279-4dc8-9aac-46fcd953f948先登记、watcher11012精确监控。c1f2ed9只读验收脚本本机提交后同步100核SHA/语法，实际核996继承答卷及996评分、源manifest保持；已保存1新attempt，共997项，running/qa_eval、worker/型号正常。4个真实新回合均100/600/100/500，QA4/3660保持。Q4最新459题、worker/型号正常，fd46ad08/6536保持，未重启或切新优化。

下一步等17题终态wake，按精确QA ID比较新旧attempt/结束原因/分数，核1013去向、真实失败和两完整流式导出后再豆包full新scope。不得重放plan/seed/resume/补Judge/accept_scoring及任何旧发布恢复脚本；不强改失败成功或补0。完整懒加载、Q4原18隔离、原scope/资产/分与历史保持。当前审计audit/20261119-qwen-persist-recovery、主实验state/checkpoint-watchers已更新，推送SHA回执见delivery.json。

## 2026-11-19 22:08｜Qwen持久化恢复、实际版本修正及17题新尝试授权

当前入口改为产品项目audit/20261119-qwen-persist-recovery/{README.md,delivery.json,watchers.json}及主实验state/checkpoint-watchers。Q4原3556c7最新455/1013、worker/型号正常，fd46ad08与watcher6536保持；本轮未重启Q4。以下原21:00“仅恢复七题/43及671不可重跑”的限制已由用户最新明确授权取代，原结果及失败历史仍完整保留。

Qwen4c5f90持久化180秒等待失败，保存1007题。找回3个已完成产品回合，原答卷一致；独立seed继承1010后仅运行3个未执行QA。0e3686现completed_with_errors，1013题齐、1011 execution completed/2执行失败、1005有效ATM分，原1002有效回执保持。六现成答卷同冻结batch仅补Judge，辅助活动scoring-0d4fa66aef1e4a8c8e3c457977712156，wait75fbfd92-410c-4170-bac1-5f4408802304/watcher5955已精确核存活。旧bd347d8c终态事件已处理。

3d32090将活动列表统计移到状态锁外，b4cb0ae读取已提交统计并叠加实时进度。两早期98/99启动项被zzzzzzzz-full-lazy.conf覆盖；先前只看PID产生误判，0e3686三题仍在旧目录跑，不能归因新补丁。dfb513d修真正生效项后，8874 PID3279790的/proc/cmdline及四文件SHA确认qwen-live-list-8b6da36实际加载；保护PID保持。最新1010题独立并发验收保存14.93/11.59秒、408列表读、RSS572040KiB、源manifest及评分保持。本机/100最新147项均通过；原远端5模型适配失败在baseline复现。241秒原综合write的唯一根因尚未复现，无本轮新增OOM证据。

用户明确授权最新版定点处理17个Agent异常（11步数、2planner、2guard、1timeout、1model_error），保留原run/答卷/分/失败，保存新attempt，优先于豆包。3739235单次retry_anomalies.py本机提交后同步100验SHA/语法；17题精确ID/原指纹与分布已核。尚未seed或resume；六补评分核1005旧有效回执及六新分后，单次seed继承其余996题、原1013保持；每次resume先新wake再单次POST并保存映射。预算100/600/100/500、QA4/3660、reasoning/graph、冻结ATM/Judge及原scope保持。两完整流式导出验收前不启豆包；完整懒加载已上线两端，Q4原18隔离保持，不启动Hard/16题包、不改8772/8191/153或其他服务器。提交推送回执见审计delivery.json。

## 2026-11-19 21:00｜Qwen全1013终态分类后仅恢复七个服务故障

Qwen f41436 completed_with_errors：1013均执行、1002有效ATM分，QS有效均值0.6586843988790096但total_score=null。严格筛出7个未交卷服务超时/502，c9179c1先本机验证commit、同步100校验SHA，再先wake单次resume为4c5f90；继承1006题、原scope/失败史保持，无服务重启。1002评分回执及答案指纹逐项一致，另4未评分答卷的答案/状态/媒体一致。真实新回合预算100/600/100/500、QA4/3660及冻结ATM/Judge保持。新wait560dfaf0-1bae-49e6-8d60-b9305b7c8e16/watcher86994；Q4原fd46ad08/6536保持，已401题、worker/GPU正常。

两正常答卷仍缺评分（QA71582c85、bfe15c10，完整ID见审计），resume不自动补profile评分；恢复空闲后精确同batch补Judge，不重跑Agent。43/671原失败已有答卷，禁止自动重试/改成功/补0；预算耗尽等也保留。1013每题去向、评分与两完整流式导出尚未验收，豆包尚未启动。UI行号随暂缺7题压缩，后续以qa_id定位。测评RSS/HWM约1.36/1.88GiB，系统可用约64GiB，/home约13.5GiB。旧一次脚本已消费禁止重放。主实验state/checkpoint-watchers及audit/20261119-qwen1013-acceptance/{README.md,delivery.json,watchers.json}为现行入口。

## 2026-11-19 15:59｜Q4正式采样生效，恢复GPU0后保留196题续评

psh a5daf519与main 28ba9e6已是本分支祖先。只读1538772最新实际任务，产品连接8195，以local模式启用qwen35_nonthinking；磁盘q4km.json未被加载，8230属于实验副本，均不复制。正式采样temperature0.7/top_p0.8/top_k20/min_p0/presence_penalty1.5/seed42/enable_thinking=false；Agent reasoning、100/600/100/500及失败工具过滤保持。f75c105新增环境模板，并在显式产品升级续评时冻结采样开关；2e99113修产品版本配置持久化。两者均已验证并发布100Q4，Qwen产品配置不动。

进一步发现Q4模型PID1583在启动时CUDA初始化失败、长期CPU推理。d0fc404的一次性脚本已提交后同步SHA验证，先取消精确b5c51a并核测评/产品空闲，再仅重启原模型unit。新PID1465949已在原GPU0，显存6038MiB、4槽各16K、型号/原启动脚本SHA正确；受保护产品/测评/WeMM/8772/8191进程保持。实际测评生成已恢复，日志随并发负载变化，不能把单点45token/s当稳定吞吐。

新wake先于单次resume；Q4当前3556c7继承196题、18隔离，逐题答案/元数据/执行状态及154份完成评分全匹配。原scope/失败历史保留，retry_qa_ids=[]。Qwen f41436保持。Q4 wait fd46ad08-b7ee-4371-b882-3cf8fd304b0b/watcher6536；Qwen ce0022c2-ca23-48b8-8c0e-27f73c166e69/watcher91971。主实验state/checkpoint-watchers及正式配置watchers为现行映射；旧936ee9c3已cancel、2572已停止。正式发布stage/stop/activate/resume及GPU恢复stop/restore/resume均已消费，禁止重放。

完整懒加载已上线，两端实际页面/节点/分块及完整两导出验收见下节；本轮不回退。QA4/3660、1013、reasoning/graph、ATM v5/豆包Judge保持，整轮终态评分及两导出待wake验收；Qwen全部验收后才接8874豆包独立full。不启动Hard、不发布16题包、不改153或1008772/8191。证据：产品项目audit/20261119-psh-formal-config/{README.md,delivery.json,watchers.json,gpu-restore/}。

## 2026-11-19 15:30｜完整懒加载已上线并通过长轨迹与在线验收

18146f7/41546d8/c9fe1eb/c12f396均已提交并push。1008872/8874已启用格式3增量存储、指标/单题核心轻读、节点分页/正文分块、按需评分及固定版本流式两导出。真实浏览器已展开节点与内容分块；修复EnvironmentFile覆盖导致旧前端继续生效的问题，实际HTTP和进程环境均已核。

真实101题含全部18条超长轨迹，48读/4写共942读/4保存，RSS峰值1.67GB，最长保存150.54秒，答案/评分/元数据SHA保持；整组读取最大15.92秒。两端在线API/两完整导出通过。后端1692项及前端832项通过；1项旧前端、5项候选模型管理失败基线复现，完整结果见审计。Qwen旧索引数值类型已修，729份评分回执全匹配，原压缩存档不变。

最终Q4 run86771b继承178题、Qwen runf41436继承740题；15:30附近快照181/749题，worker正常，各4产品回合，RSS各约0.97GB。原scope/分数/失败史/18隔离保持，100/600/100/500与QA4/3660、reasoning/graph、冻结ATM/Judge保持。8872/8874 PID1213513/1213800；保护产品/模型/8772/8191 PID保持。

现行wake：Q4 54732136-a7e3-4016-9784-da122b283b3d/PID91966，Qwen ce0022c2-ca23-48b8-8c0e-27f73c166e69/PID91971；已精确核验，旧wait取消，禁止重复登记或重放发布/resume。完整1013及终态评分/两导出仍待wake验收，Qwen验收后才接豆包独立full。当前状态取代下方历史中的“完整懒加载未完成/未部署”。证据：产品项目audit/20261119-full-lazy-results/{README.md,delivery.json,final-live.json,watchers.json,web-activation-fix/}及主实验state.json。

psh正式代码已在本分支祖先中，无新提交需要重复合并。新增配置对齐以用户指定1538772为线索，只读核其实际产品与参数；保留四项推理上限、失败工具过滤及本轮懒加载，不将实验/消融配置直接覆盖当前1013协议。

## 2026-11-19 13:34｜18条历史轨迹定点隔离已上线，两路已续评

- 测评修复 `fcb32bd` 已部署1008872/8874（PID614203/614225），包含47523cd活动读取内存修复；本机100项、100候选100项通过。种子安装辅助脚本 `73c45eb` 已验SHA并push，feature分支远端一致。产品、模型及其他实例保持原版本。
- 针对Q4原run `62cc28` / generation `6d296ab38f414887a55fc0aade1672b0` 的18条轨迹，在完整解析前选择轻状态；保留101条答卷、执行状态、分数、失败历史和1013分母。原不可变检查点及18条归档保持；隔离题不自动重跑Agent或补Judge。
- 原563MiB压缩检查点生成73MiB轻状态。独立流式比较全部非隔离轨迹字段，双方规范流SHA均为 `9ae2f3a559b00091a41e60d86134c239dc540a0355999ae424f5416523b9d9ca`；安装验SHA和原指针保持通过。离线生成最大RSS2.87GiB，独立校验最大RSS3.77GiB。
- Q4新run `20261119-133056-2026.11.17-atm-sources-addresses-current-resume-bfe3ee` 继承101/剩912/18隔离；Qwen新run `20261119-132135-2026.11.17-atm-sources-addresses-current-resume-2f8ee5` 继承679/剩334。验收时两路qa_eval/running、精确worker=true、各4产品回合、型号匹配，Qwen已保存691条。100/600/100/500、QA4/3660、reasoning/graph和冻结ATM/豆包Judge保持。
- 8872真实并发读取：隔离题1.40秒/20KB且三类重轨迹长度0、分页3.20秒、总览0.52秒、active-work0.15秒。读取前后Q4 RSS约1.70→1.71GiB，HWM3.42GiB保持；Qwen RSS2.26GiB/HWM3.92GiB，系统可用约65.9GiB。本轮现场结果不能替代全程验证。
- 两路wake均先注册后恢复：Q4 `eac4aef7-a65f-4e13-a817-0c2f5117df86` / watcher60310；Qwen `98e5080b-f49f-4023-b295-5876c0fb4112` / watcher57594。listener healthy/queue/dry_run=false；终态、worker、型号、磁盘、无进展及连续探针失败均触发续接。
- 完整分块存储及节点懒加载仍是本机未提交草稿，未部署。本次完成定点旧轨迹隔离。两轮完整1013答卷、评分、两导出验收仍待后续wake；Qwen验收后才接豆包独立full。stage/activate/seed安装/两次resume均已消费，禁止重放。

证据：`audit/20261119-oversized-trace-quarantine/{delivery.json,real101-preservation.json,install-seed-response.json,live-acceptance-summary.json,q4km-concurrent-read-acceptance.json,watchers.json}`；活动映射以主实验`state.json/checkpoint-watchers.json`及100`active-runs.json`为准。


## 2026-11-19 02:22｜Q4 OOM修复并从95题续评，两路异常监控已验证

01:51内核OOM杀死8872测评PID976050，匿名RSS62616860KiB；自动重启后62b2fc标interrupted，保存95题及81有效ATM评分。47523cd已本机提交并完成100候选验收：活动读取复用一致快照及不可变完成轨迹，同run历史完整读取合并在途解析。仅8872切至独立oom-read-47523cd/PID1164820，其余六个保护进程PID保持。既有云模型/清理覆盖层已取证保留。本机131项、远端129项通过；真实并发读取RSS仅增加约122MiB、峰值保持，但列表14.15秒/单题14.96秒，性能尚未完全解决。

先注册新wake，再单次恢复为Q4 `20261119-021603-2026.11.17-atm-sources-addresses-current-resume-62cc28`，继承95/剩918，原scope、已完成答卷和有效分保持。Qwen `20261119-013722-2026.11.17-atm-sources-addresses-current-resume-842598`保持运行，02:22已保存276题，两精确worker及型号匹配。真实新回合限额100模型/600工具（搜索100/其他500）已核，QA4/3660、reasoning/graph与冻结ATM/豆包Judge保持。

旧Q4监控因83,769字节事件超过64KiB而发送失败；现白名单事件约650字节，完整证据落盘，再经本机wakecodex emit登记并交queue。新Q4 wait `1ac4b69e-0f4e-4a1e-a2a8-0818c21ab968`/watcher9111，Qwen wait `1ab1c834-d97f-4459-b140-a332e4d2ea3b`/watcher8274，均已核精确快照，listener healthy/queue/dry_run=false。旧两wait已对账cancel，旧Qwen进程在新监控通过后停止。监控覆盖终态/worker/型号/磁盘/无进展/探针异常；本轮未新增独立内存阈值告警。

完整分块存储和节点懒加载仍是未提交、未部署草稿；首次读取巨型旧检查点仍会完整解析。stage/activate/resume均已消费，禁止重放。当前活动映射和推送回执以产品项目 `audit/20261119-q4-oom-recovery/{README.md,delivery.json,watchers.json}` 及主实验 `state.json/checkpoint-watchers.json` 为准。Qwen1013答卷/评分/两导出验收后才接豆包独立full；不启动Hard、不发布16题包、不改8772/8191或其他服务器。后续本机验证commit→同步100验收→push。

## 2026-11-19｜有限推理预算已激活，两路原scope续评

1008291/8294已独立发布ffec2be，每题真实生成请求100、工具600（搜索100/其他500，搜索计入总额，两个分项互不借额）；收尾在上限内，HTTP重试和工具内VLM共用模型额度，连续失败工具移除。普通非推理行为保持。产品243项、测评71项远端候选通过；恢复配置快照daa1f15本地及100各86项通过，显式升级只替换四个调用上限，原配置来源完整保留。

Q4新run `20261119-013809-2026.11.17-atm-sources-addresses-current-resume-62b2fc`继承92、剩921；Qwen新run `20261119-013722-2026.11.17-atm-sources-addresses-current-resume-842598`继承249、剩764。原scope、历史有效分/失败与取消记录保留，仅未完成题进入新预算；模型/题集/Judge冻结、QA4/3660秒、reasoning/graph保持。两路已出现真实新回合的reasoning-bounded-v1计数，Qwen已完成首批两题。原run快照提交指针SHA经切换与恢复核保持。

Q4按此前授权移至GPU0/PID888621，模型/8100/4槽16K及权重路径保持；切换前GPU0空余13.4GiB。两产品PID891823/892400，测评PID976050/976123；8772/8191及其原PID11560/2371432保持。独立发布未覆盖共享旧根；源码本地commit后同步，局部适配保留、SHA和AST核只增resume_run调用上限快照。

先新wake再各单次resume：Q4 wait bfeae5a2-a58f-418f-88a0-6a537b1fec4b/watcher107，Qwen wait d2a979ad-0e47-4d76-af4a-1ab1ffc9f3ab/watcher99457。精确映射以主实验state.json/checkpoint-watchers.json及本轮resume-watchers.json为准。stage/activate/模型切换/resume-snapshot/两次resume已消费，禁止重放。完整轨迹分离与节点懒加载仍为本机未提交草稿，本轮未发布；既有读侧/冻结轨迹复用已在两测评启用，不能据空闲API毫秒响应断言活动长尾读取完全解决。

证据：产品项目 `audit/20261118-reasoning-bounds-release/README.md`、activation-response.json、resume-snapshot-response.json、actual-turn-budgets.json及两份resume intent/response。后续按新精确run验1013答卷、ATM评分和两导出；Qwen全部验收后才先wake再在8874接实际豆包2.1 Lite独立full，Q4并行。不启动Hard、不发布16题包、不改8772/8191或其他服务器。后续仍本地验证commit→同步100验收→push。

## 2026-11-18｜懒加载与推理有限预算规划完成，未实施

23:16核验：Q4旧run7955c3因180秒快照持久化等待失败，64份答卷保留；活动续跑3ece8e于23:16为qa_eval/running，70/1013，Agent77、Judge63，worker已确认。Qwen211c0d为qa_eval/running，220/1013、Agent221、Judge218；产品有4个running turn，但active-work接口超时，worker状态未核实。两精确watcher55106/4162仍运行，未重启/恢复/补跑。精确快照见产品项目audit/20261118-atm1013-three-model-full/live-followup-2315.json。

用户要求先规划：推理每题模型100次、工具600次（搜索100/其他500，搜索计入工具总量且两类不互借）。方案补齐规划/评审/上下文恢复/HTTP重试/工具VLM的共用模型计数，建议交卷计入其他工具，收尾各预留2次但包含在上界内；逐项检查批量工具，恢复不重置预算。

懒加载已核：普通概览已有metadata轻读，但共享大写锁；题目分页/单题详情仍读整轮、单题带全轨迹。方案拆轻量索引/单题核心/节点内容，增量保存重轨迹、短锁发布版本，完整两导出显式流式生成。性能数字均为验收目标，尚未实施或压测。当前1013三模型沿用冻结协议，本轮未改源码/配置/服务器或重跑；原监控和续跑约束保持。

主方案：`/Users/jzousz/.codex/worktrees/telemetry-latest-main/sentrix-local1171-resume-20261031/docs/refactor/2026-11-18-lazy-read-and-reasoning-limits-plan.md`；审计入口：`audit/20261118-lazy-read-reasoning-plan/README.md`。接手按方案A–D实施，后续本地验证commit→同步100验收→push，对应产品/测评真实空闲后才激活。以下时间段是既有操作历史。

## 2026-11-18 22:11后｜Q4复用冻结轨迹，保留64题续3ece8e

7955c3于21:10因快照等待180秒再次failed，64答卷/52有效ATM分及4评分失败保留。4d3d477冻结完成轨迹并复用其复制/编码压缩片段；本地1657、100候选129及真实64题两导出解压SHA通过。首轮冻结68.711s+写20.154s，重复copy0.030s/write6.660s；现场复制约0.04–0.10s、写42–61s，仍重写完整压缩文件。只1008872核产品/测评真实空闲后切q4-trace-reuse-release/PID3833360，含原2cbc6cf读优化；其余五保护服务PID保持。空闲API六次0.4–7.1ms，运行中有一次5s超时，后续普通精确worker探测通过，不能称延迟已完全消除。

先新wake ad9b42d5，再单次resume，活动run20261118-215717-2026.11.17-atm-sources-addresses-current-resume-3ece8e，继承64/余949，原scope不变。新前64行JSONL与原SHA完全相同（02da892d…955ffc）；原失败与有效分保持，未重试已完成Agent。最新Q4 69/1013、Qwen211c0d 165/1013，两者qa_eval；Q4新精确watcher55106，Qwen4162保持。QA4/3660、reasoning/graph、1013与冻结ATM豆包Judge不变，未改Agent预算。

证据与接手见audit/20261118-q4-trace-reuse/{README.md,delivery.json}及主实验state/checkpoint-watchers。旧wait b92d8b16已处理；本轮stage/benchmark/activate/resume均已消费禁重放。继续保留原scope/资产/答卷/有效分与失败史，只续未完阶段，每次新恢复先新wake。Qwen全1013答卷/评分/两导出验收后才接豆包独立full；不启动Hard、不发布16题包、不改8772/8191或其他服务器。以下带时间的旧状态保留作历史。

## 2026-11-18 19:01｜状态API恢复通知须连续三次确认

Q4 2d4f47dc事件又是一次短暂响应，随后5秒探针再超时；保留原52题，日志已记录下一条53题快照完成（copy19.562s/write32.829s，实际检查点再核）。三个旧回合在18:58到时结束，最后一回合仍推理；Qwen18:59已34/1013答卷与评分。仅本机watch.py将已知故障的恢复通知改为连续三次精确worker探测成功；超时或探针异常清零计数，终态/worker缺失/型号/磁盘检查仍优先。7项模拟通过，最初模拟的停止异常被业务捕获，修正测试停止信号后重验；业务实现未因此更改。监控仅本机运行，无需同步或重启服务器。新wait/PID及最新进度见产品项目state.json；读侧候选2cbc6cf仍待对应实际空闲后启用。


## 2026-11-18｜Q4状态接口超时，读侧优化待空闲激活

7955c3仍QA52/1013，原scope四个产品回合有实际推理，8872同步HTTP线程池排队，状态接口连续超30秒；openapi异步接口可响应。本机修复重复详情在事件循环共享等待，避免占满HTTP线程；运行态跳过缓存体积遍历，终态达到64MiB后停止遍历。48并发重复详情下状态接口及异常恢复回归通过，完整1653测评测试通过。先commit后同步100独立候选组合验证；业务正运行，本轮不重启。新监控明确记录status API超时、worker存活未核，转读精确检查点及真实产品事件，API恢复/终态/无进展/资源故障唤醒。Qwen稍后已完成构建收尾，18:33进入qa_eval并保存9/1013题；网关实际模型请求持续成功。活动映射与最终回执见产品项目audit/20261118-atm1013-three-model-full/state.json及audit/20261118-q4-read-pressure/。

## 2026-11-18 18:04｜Q4大快照修复并保留51题接续

Q4原90f21f因180秒快照等待失败；51题的run.json为2.17GB，最大单题轨迹334MB。de88f01先本机验证commit，再发布1008872独立q4-checkpoint-release：进程内快速复制、逐题一次编码、可选gzip无损存储及读取/恢复/分析兼容。远端state排空适配已回收本机，冻结协议/预算保持。本地1649项、93定向、Ruff/8文件Mypy通过；100实际93项、真实51题解压逐字节SHA通过，孤立copy15.247s/write9.814s、单份压至334MB；运行中首条慢快照约23.7+28.9秒。启动时仍记录过列表15秒超时，尚不能认定列表延迟完全消除。

仅8872空闲切换，PID2527943；8874/两产品/8772/8191保持。新wake先于单次resume POST，7955c3继承51题/剩余962，父90f21f及原scope保持；原51行JSONL SHA=d6de5be6440ef4fb31f7d84acd7ced33845e88ff35e715bd12428f69830248c0，与新前51行完全一致。现qa_eval/52题、实际4槽工作；不是仅队列受理。原评分有效分、缺项/失败历史保持，终态须精确补齐并验1013答卷/ATM评分/两导出。

活动Q4完整ID：20261118-175624-2026.11.17-atm-sources-addresses-current-resume-7955c3，新wait f0e83446-d246-40b5-83f6-e3cf1e219516/PID4158。Qwen211c0d仍11034/11034材料processed、finalizing、QA0，原wait0bda9c0b保持，watcher20927替换为4162。27aaa87监控绑定精确ID，poll_count不计业务进展，失败保留stderr。旧Q4wait7f3c8516已消费；启动检查中两次失败均在业务操作前退出，修正commit后同步，未重复POST。Qwen完整验收后才接豆包；不启动Hard、不发布16题包、不改8772/8191或其他服务器。

详细状态及接手入口为产品项目audit/20261118-atm1013-three-model-full/{README.md,state.json,checkpoint-watchers.json}，验收/限制/推送回执见audit/20261118-q4-checkpoint-recovery/。本轮stage/activate/resume已消费禁重放，后续仍本地验证commit→同步100验收→push。

## 2026-11-18｜列表接口避开大快照锁等待

用户反馈`/runs?page=1&page_size=20&group_tasks=true`超时。根因是活动列表生成摘要需获取RunState锁，后台大快照复制会长时间持有此锁；`/active-work`还会在持任务注册锁期间等待该锁，间接阻塞列表。此前日志复制约47秒/写入约57秒，前端10秒超时。

本机cea61d3、928845b维护脱离运行状态的列表缓存：状态锁可立即取得时生成并复制瘦列表摘要，锁被占用时返回最近缓存；active-work同样非阻塞读取且保留真实worker存活状态。active_run_ids先释放注册锁再查询状态。完整答卷、轨迹、持久化及评分协议保持。

本地最终1643项PhotoBench测试全部通过，145项定向测试、Ruff/格式/Mypy及diff检查通过。一次全量中的1秒并发读测试曾计时失败，定向及最终完整重跑通过，未更改该测试。100现有两份部署适配通过精确patch合并并核AST只涉及本次10个方法；适配后的候选、源SHA和单次安装脚本见仓库deploy/photobench/20261118-runs-nonblocking。

100两套实际运行组合的锁占用验证均通过：1013题完整摘要约12ms，20次占锁读取最大0.4ms；resume组合84/84测试通过，shared组合80通过、4项旧构建恢复测试失败在原服务器基线逐项复现（该实例未合f8a75a5，本轮保持）。验证脚本最初inspect.py遮蔽标准库，已本机59f7d99更名preflight.py后重验，原失败记录保留。

8份发布资产SHA一致，17:19已同步三份suites.py；云端型号、清理与原scope续跑适配保持。只空闲重启8772，PID1497→2371432，93条索引扫描ready，LAN列表200/0.023秒。8872/8874源码已同步，进程194991/194992及三产品PID保持；后端修复尚未在两旧进程激活。8874仍有Qwen任务；8872活动注册中有失败残留且产品有历史pending/receipt，后续核实际任务与检查点后再单独激活，禁止直接重放install.py。完整回执与push状态见产品项目audit/20261118-runs-list-nonblocking/{README.md,delivery.json}。

同期只读发现Q4原续跑90f21f于16:48:20 failed/qa_eval：落盘等待180秒超时（target1064/written1063），51份答卷保存。Qwen211c0d仍running/finalizing，11034/11034材料、失败0、QA0。Q4旧wake7f3c8516于16:46因连续三次探测失败已排队，尚无完整故障恢复；Qwen20927监控继续。下一次接续先读本次Q4失败metadata与原probe错误，检查大快照耗时、内存/磁盘及实际产品任务，修复后保留51答卷续原scope；新wake先于resume，禁止重放launch。不能以列表优化已发布当作Q4落盘故障已解决。


## 2026-11-18｜Marvell迁移候选文件已备，尚未导入

用户授权先准备配置，之后决定是否切换。5430262先本机验证commit，再同步100的/home/realmagic/xy/diagnostics/marvell-migration-20261118，三文件SHA及系统libnm解析/verify通过。候选绑定enp12s0及MAC，保持192.168.0.100/24、网关/DNS，autoconnect=false；只存用户目录，尚未导入或激活，因系统写入需sudo认证。管理员可sudo python3该目录prepare.py --install，仅导入不启用。原两接口地址、默认路由与活动连接逐项核保持。

正式切换前仍须指定Marvell验证当前网段/网关、安排断网窗口及调整固定Intel网口的watchdog；本轮未实施。证据、导入命令与推送回执：产品项目audit/20261118-marvell-migration-prep/{README.md,delivery.json}。温度采集继续，主线程业务/测评未操作。

## 2026-11-18 11:56｜100独立温度与网卡取证已启用

侧聊按用户要求新增30秒采集器，代码a2a41b9先本机验证commit，再同步100逐SHA验收。用户单元sentrix-nic-thermal-recorder.service已enabled/active，PID459313、NRestarts0、Linger=yes；连续样本间隔30.05秒通过。日志/home/realmagic/xy/diagnostics/nic-thermal/logs/samples.jsonl，32MiB×4轮转约128MiB，记录hwmon/GPU温度、两物理网卡累计收发/错误和PCIe/AER状态。Intel enp11s0无温度接口，明确null，另一网口PHY/MAC约56℃不能代替。没有切网口或重启业务；主线程测评与监控继续自行管理。

同主板/型号/固件上游报告指向PCIe异常状态变化，尚无该报告最终确认修复；单独pcie_aspm=off已被报告者更正无效。可先用现有Marvell10G口作对照，尚未实施。完整证据、来源、停止命令及推送回执：产品项目audit/20261118-nic-thermal-recording/{README.md,delivery.json}。

## 2026-11-18｜题集评分默认值与运行配置回显修复

用户截图显示开放式勾选，但8872/8874两活动续跑90f21f/211c0d实际均冻结atm_qs_v1，未改错评分。根因是启动表单按相册ID的atm-前缀选默认，日期命名相册误判；表单也未绑定运行快照。改为按所选qa_set自动选择，ATM系列默认QS，其他PhotoBench题集默认开放式；保留人工单选/双选。运行中独立读取精确run的冻结配置及GT开关，标明run/题集；查看历史记录时保持活动任务配置。结果与补评初始标准也优先读取冻结值，轮询保留人工选择。未读取到冻结配置时显示读取状态或错误。

67项相关前端测试、生产构建及lint通过（保留现有警告）。全前端832项中831通过，ChatView旧夹具缺模型接口响应的1失败在未修改def8737基线独立复现。变更仅前端；部署脚本publish.py先校验源文件SHA及两run冻结配置，更新静态资源与对应源码，不重启服务。业务1b2c04f已先本机commit后发布1008772/8872/8874；三份源码副本15文件与两份实际静态目录4文件共19项SHA通过，旧资源保留。六服务PID与两run冻结评分SHA保持，无重启。三端HTTP6资源与Edge页面验收通过：两活动任务ATM勾选、8874查看历史仍绑定当前运行配置，8772切PhotoBench后开放式勾选。推送回执见审计delivery.json。审计：产品项目audit/20261118-scoring-selection-ui/；两run监控及三模型顺序保持。

## 2026-11-18 11:15｜GPU恢复，ATM1013两轮从原scope续跑

11:06核149内核/595.99.02两张3090可用，WeMM及8291/8294健康。原Q4误CPU装载已按原unit恢复GPU1/PID191317，Q4_K_M、4×16K和Q4_OK验证通过；十条旧pending及其他任务保持。

发现突然重启的状态恢复未写scope_build，原resume接口会拒绝完成未完构建。本机f8a75a5依据中断full/build原阶段判定未完构建，并保留显式finish_incomplete_build和完整导入条件；192项本地、83项远端发布组合及Ruff/格式通过。远端现有型号/清理适配保留，AST核仅resume_run变化。独立复制测评应用至/home/realmagic/xy/benchmarks/atm-bench/experiments/atm1013/releases/resume-release，仅8872/8874切专属unit，PID194991/194992；原共享源码SHA及8772/8191 PID11560/1497保持。

两次resume各一次成功，原scope/11034导入及阶段成果保持，原中断历史和快照指针SHA不变。活动Q4为20261118-111519-2026.11.17-atm-sources-addresses-current-resume-90f21f，父e53f3c；Qwen为20261118-111529-2026.11.17-atm-sources-addresses-current-resume-211c0d，父7fcbea。均running/pipeline_processing且worker_alive，QA0；Q4材料11034/11034、finalizing，Qwen从3778/11034继续。执行器mode=reuse，属于此次full原scope的检查点续跑；1013题、reasoning/graph、QA4、3660秒及冻结ATM/Judge配置保持，未重新导入。

GPU wait4482eaa1已消费；新Q4 wait7f3c8516-d9f0-48b8-8230-e27245052c75/PID20926，Qwen wait0bda9c0b-9a26-4661-90a8-ed6dd6a08932/PID20927，注册先于恢复，每60秒精确探测活动映射。原launch-response保留，active-runs.json和resume响应明确父子ID。四份脚本逐SHA验收；本地commit→同步验收完成，推送回执见audit/20261118-atm1013-three-model-full/resume-delivery.json。侧聊16题包未发布100。

接手读同目录state.json、README.md、resume-active-runs.json和本次事件，禁止重放安装/模型恢复/resume或原launch脚本。异常保留完成数据继续原scope；Qwen1013答卷/评分/两导出验收后才接豆包独立full新scope，并先注册wake。三轮验收、比较及监控收尾仍待完成。

## 2026-11-18 10:55｜100连接恢复，GPU驱动阻塞原两轮

SSH于10:50恢复，现场内核6.8.0-149-generic没有NVIDIA模块；两张3090在PCI可见，nvidia-smi失败。现有595-open模块覆盖到138，当前595.84；仓库提供149模块，安装模拟涉及16升级/2新增/1旧模块移除。realmagic无sudo免密权限，需管理员在100本机完成驱动恢复，命令及影响见audit/20261118-atm1013-three-model-full/ADMIN-RECOVERY.md。未安装系统包、改启动内核或重启主机。

两原run均interrupted/QA0；Q4 e53f3c原11034份输入全部processed、停finalizing，Qwen 7fcbea为3778/11034、失败0。两端active-work空、recovery-plan均can_resume/剩余1013；同scope原资产、导入、记忆与历史保持。DB图片数包含派生帧，pipeline_receipts running是重启前记录；当前WeMM无CUDA、8291/8294启动失败循环。Q4模型曾CPU装载，恢复时须核空闲/GPU1容量后按原unit恢复CUDA，不能直接开始QA。

旧Q4/Qwen/连接恢复wait全部消费。新GPU恢复wait 4482eaa1-4e6e-4cc3-a353-31e2fd564bef、本机PID15388，每60秒只读检测，两卡恢复/探针连续三失败/24小时通知原线程。ab3ba89先本机语法检查commit，再仅新增100实验目录inspect_reboot.py，远端业务Python编译、真实检查点/DB/GPU路径与SHA验收通过；业务/配置及侧聊16题包未发布。推送状态以gpu-recovery-delivery.json为准。

GPU恢复后先核两卡/磁盘/WeMM/产品/原pipeline与turn，再新注册两wake、一次性resume原run并finish_incomplete_build=true，继续原full的检查点。保留原launch响应及历史，新run_id须写显式活动映射并更新probe；原3660秒/QA4、reasoning/graph和冻结ATM/Judge保持。当前尚未resume。Qwen1013答卷/评分/两导出验收后才接豆包，Hard子集不启动。详细证据见reboot-inspection.json、reboot-recovery-plans.json和state.json。

## 2026-11-18｜本地ATM小测扩为16题

按用户要求保留原10题，在新版本加入六道涉邮件题，数值/列表/开放各新增2道，合计5/5/6。覆盖单封事实、日期、多邮件金额汇总、证据不足拒答、邮件ID交付和Hard邮件关联照片。新版候选2026.11.18-atm-smoke-16q/atm-bench-smoke16，默认atm-smoke-16q，另有email6及旧10/main6/hard4入口；16图/3视频/9邮件独立物化，官方原行、评分指纹、来源ID/时间/摘要/原对象完整。

原固定10题包及主集1013未改。现行加载与五入口预检0错误0提示，9邮件解析/元数据、28材料SHA、来源/媒体评分和临时重建45文件一致通过。生成器scripts/extend_atm_smoke.py；审计产品项目audit/20261118-atm-smoke-email-expansion/README.md。仅本地维护，未同步100或运行模型；主对话活动run和连接恢复监控保持。

## 2026-11-18 06:06｜100局域网不可达，已挂连接恢复监控

06:03两条精确run监控同时因连续三次SSH失败触发，通知不代表测评终态。现场核100 SSH报No route to host/超时，HTTP8874超时，ARP未解析；本机192.168.0.52可连路由器及153，100实际主机/服务状态暂不可读。

最后可信快照为06:00：两轮11034份材料均导入成功、失败0；Q4媒体处理1655/11034，Qwen996/11034，处理失败0；均仍pipeline_processing、尚无答卷。当前不能确认仍在运行或已停止，豆包继续等待Qwen完整验收。

两条同因事件已在本轮合并处理，旧Q4 wait 5342e16f与Qwen wait b8a0d160均消费；若旧Q4通知随后到达，先读state.json，勿重复登记或重启。新连接恢复wait为0ee206e8-a68c-4528-a46b-7c2368d88d7d，本机watch_connection.py/PID60866每60秒只做SSH连通检查，SSH恢复或24小时仍不可达时通知同一主线程。旧精确run watcher已正常发事件退出。

本轮无远端写入/重启/恢复请求；本机新增连接监控7aff59d已语法检查、实际不可达路径验证并commit。100不可达，本轮后续push暂待恢复后核验；已发布上游仍0f61b14。该监控仅本机运行，不向服务器传凭据。证据与精确run见audit/20261118-atm1013-three-model-full/{connectivity-incident.json,state.json,connection-watcher.json}。

连接恢复后先核两run、产品pipeline/Agent、GPU、磁盘；仍运行则注册新精确wait并恢复run watcher；若失败按既定授权保留阶段成果修复续跑，禁止重放launch。Qwen完整1013答卷/评分/两导出验收后才接豆包，三轮比较与最终收尾仍待完成。

## 2026-11-18｜ATM1013两轮全链路已启动并接入精确监控

按用户授权，100的8872 Qwen3.5-4B Q4_K_M与8874 qwen3.7-plus并行运行。均为atm-bench1013题、full新scope/新记忆、reasoning=true、graph_enabled=true、QA并发4、单题等待3660秒；统一冻结ATM native_v2/v5及豆包2.1 Lite Judge，GT图片/元数据关闭。Qwen正常结束并验收1013答卷、评分及两导出后，8874接doubao-seed-2.1-lite；豆包尚未启动。

|阶段|精确run ID|现阶段|
|---|---|---|
|Q4_K_M / 8872|20261118-043111-2026.11.17-atm-sources-addresses-current-e53f3c|running / photo_import|
|Qwen3.7 Plus / 8874|20261118-043128-2026.11.17-atm-sources-addresses-current-7fcbea|running / photo_import|

两端实际型号发现、冻结1013/SHA、共同评分提示词一致、全11034份材料路径预检通过。新scope各含run时间，model_deploy均done，原答卷未复用。导入最新processed分别7663/1970，失败0（仅启动快照，后续读精确run）。Q4权重SHA及Q4量化、4×16K、Q4_OK短生成通过；仅恢复既定GPU1服务并刷新8291容量探测。云端推理声明128K；系统reasoning开关与原生模型thinking分别记录，实际QA轨迹待进入答题后复核。

资源准备：六份离线部署DB冷备压缩并解压SHA一致，释放10.55GiB；原始冷备路径各附.db.archive.json可恢复映射。首次系统Python缺file_digest在首文件读阶段失败，无写入；改业务Python3.12完成。8874历史results迁至/home/realmagic/xy/benchmarks/atm-bench/results-cloud，159文件/2117301466字节SHA逐份一致，原路径保留软链接，空闲重启8874；历史数据保持。未变更8772/8191。

本机ops先语法检查与commit（27d250c/da5c55b/73d2c3c/516894c/c1346a6），再传100；五份远端脚本SHA与已提交本机一致，实际运行验收通过。业务源码仍d44e834+100-reasoning-context，本轮仅实验运行准备与专属模型unit覆盖；单次prepare/launch禁止重放。代码推送状态以审计delivery.json为准。

wakecodex本地listener健康；Q4 wait 5342e16f-9ed6-47c5-a3a7-03c415cade8a、Qwen wait b8a0d160-bad2-4c64-b6bc-71cbf90aa009，均在任务前注册，回到主对话01a1e782-4348-7b70-8dc5-aec2d8e20c82。本机watcher PID43440/43441每60秒读取精确提交快照与worker，终态/worker异常/型号变化/磁盘低于1.5GiB/两小时无进度/连续三次探测失败写事件并唤醒。token仅存本机私有目录。

接手先读audit/20261118-atm1013-three-model-full/README.md、state.json及对应事件/latest。异常按用户授权定位修复并保留已完成答卷和分数续跑；修复续跑前注册新wait。Qwen验收后先注册豆包新wait，再建独立full新scope；三轮完整验收、比较及监控收尾仍待执行，不重复POST。当前按事件监控等待，未完成测评不报最终成绩。

## 2026-11-18｜1013题全集与三模型全链路测评交接

默认题集atm-bench已替换为完整1013题，博物馆题首答案ID日期0904→0905，其他1012题保持；主集相册2026.11.17-atm-sources-addresses及名称不变。先本机数据提交6476d88后发布100共同题包，8772/8872/8874真实API均为1013题、预检0错误，六图逐端18次访问通过。发布资产见deploy/photobench/20261118-atm-main-default，工作区完整证据audit/20261118-atm-museum-qa-correction/replacement/。旧发布脚本已消费，不重放。

用户已授权主对话执行以下三轮，侧聊只交接、尚未启动新run：

|端口|模型|顺序|
|---|---|---|
|8872|本地Qwen3.5-4B Q4_K_M；须读取现有模型路径和配置确认身份|与8874首轮并行|
|8874|qwen3.7-plus，以接口发现的实际型号为准|与8872并行|
|8874|doubao-seed-2.1-lite，以接口发现的实际型号为准|Qwen正常完成并验收后启动，可与尚未结束的8872并行|

三轮统一：原名atm-bench主集全部1013题、ATM-Bench评分、全链路（导入→处理→记忆构建→答题→评分）、推理模式开启且放开普通模式限制、图记忆检索开启；不复用旧答卷冒充新全链路。Hard31独立，不擅自扩大本轮1013题口径。保留来源引用、候选/交付媒体、全部Agent/工具轨迹、运行配置/型号/窗口/耗时与评分批次快照。正式启动前检查产品与测评真实空闲、三个材料类型的导入/处理和GT可解析；全链路用新相册/新scope隔离旧结果，按现有流程执行。8872此前8100离线，应先恢复所需Q4_K_M实际模型服务并检查GPU容量；不要误用旧BF16。云端推理窗口已支持131072；本地按模型服务实际容量和探测结果配置，记录有效值。

主对话先读T004/T006最新现场和当前OpenAPI再生成请求，冻结三轮相同评分配置。两个首轮确认运行正常后用wakecodex对精确run注册终态/异常通知，回到主对话01a1e782-4348-7b70-8dc5-aec2d8e20c82；注册须在启动相关任务或watcher前完成。用户授权异常时及时定位修复、保留已完成答卷并从失败/未完成阶段续跑；源码仍先本机验证commit→同步服务器验收→push。每轮正常结束核对1013题答卷及评分完整性、导出和引用轨迹，Qwen完成后按上述队列接豆包，三轮全部结束后汇总对比并收尾对应监控。wakecodex的queued只表示通知已受理，验收以实际run证据为准。

## 2026-11-18｜推理128K已发布100并完成长输入验收

业务d44e834先本机验证commit，再同步100三产品8191/8291/8294各五份源码；8191保留已核运行适配。云端两产品以独立环境声明推理131072，普通配置分别8192/16384保持；8291本地保留16384及实际容量探测。输出上限和原生thinking设置保持，95%压缩阈值按回合窗口计算；普通/推理客户端相互独立。

85项专项与8191运行组合12项通过；既有health/live满线程池失败在19a0c57原基线复现。真实qwen3.7-plus接收18052输入token、返回CTX128_OK/5输出token，应用估算73554、窗口131072；同输入普通16K预算拒发。长输入实际发出两次，首次回包后验证脚本取错统计字段，第二次正确保存回执；未新建正式QA/Judge或产品会话。

首次安装在8291启动等待失败：WeMM8102此前02:23已退出。按原user unit/GPU0恢复PID1303192后，六接口及独立verify.py验收通过，没有重放install.py。产品PID1294308/1304176/1304183，测评1298797/1298799/1298801；测评源码/静态保持，当前三份runtime_connection仅更新产品版本。原历史文件清单、聊天SHA、三库核心数量及8291十条pending保持。五份源码逐文件SHA和未覆盖源码对照通过。云端8772/8874型号发现均通过；8872原8100离线保持。

部署根/home/realmagic/xy/deploy/20261118-reasoning-context128-d44e834；产品版本d44e834+100-reasoning-context。原install已消费禁重放，后续只读验收可用verify.py；验收脚本提交a1db4af/50a1415。审计audit/20261118-reasoning-context-128k/README.md，推送回执见delivery.json。

## 2026-11-18｜当前部署模型显示实际型号已发布100

业务85fb2d8先本机验证commit，再发布1008772/8872/8874；仅两份测评后端、共用ModelSelect及静态产物局部覆盖。新增只读/current-deployed-model，从产品diagnostics的vlm_base_url读取实际模型列表，复用交互执行端点解析；默认选择显示具体型号，地址变化清除旧型号，未发送生成请求。

31后端/18前端专项、生产构建/lint、OpenAPI与模块/能力登记通过。空闲重启三测评PID1045894/1045896/1045898；配置/聊天/历史与三产品PID/源码/静态及数据库保持。8772接口实际doubao-seed-2.1-lite，8874实际qwen3.7-plus；8872原8100无监听，接口明确连接失败。Edge8874聊天与重测均显示“当前部署模型 · qwen3.7-plus”，三端首页及资源SHA一致。安装脚本已消费，禁止重放；审计audit/20261118-deployed-model-label/README.md，推送回执接delivery.json。

## 2026-11-18｜时间与历史轨迹、模型发现修复已发布100

业务89e12d4先本机验证commit，再仅前端同步1008772/8872/8874；三测评PID806459/806461/806463保持，无需重启。比较时间到秒、日志时分秒，原值悬停可查；重复查看当前重测记录强制重读并滚动到答案，加载和错误明确显示。重测/聊天复用/current-model，单型号自动选择、多型号下拉，取消手填模型名；旧聊天保留endpoint_model避免发现后重置。

全量824前端及最终90项专项、构建/lint通过；Edge已完成记录b33a4a7c连续两次显示原$252.07回答与74事件，取消记录35事件也通过，重测/聊天均自动选择qwen3.7-plus，相册日期规范。8源码+3产物逐文件及三端HTTP SHA通过，三产品PID/源码/静态、原配置/聊天/历史文件与数据库计数保持，新增Agent/Judge0。审计audit/20261118-interactive-history-models/README.md及final-verification.json；安装脚本已消费禁重放，推送回执接delivery.json。

## 2026-11-18｜统一媒体与单题/聊天弹窗已发布100

本机业务d2a4fb5与关闭后状态刷新fc7f1a8已提交，发布100三测评8772/8872/8874，PID806459/806461/806463。左侧统一候选及交付的图/视频/邮件，右侧GT去重与正确答案，重测入口和JUDGE输入在展开底部并排。重测/聊天共用固定弹窗与轨迹；背景/Esc/完成均保持，×取消未完成任务并保存日志，关闭后轮询取消终态，避免聊天按钮灰置。

最终818前端/构建及本机156交互执行取消、85运行聊天版本等专项通过；100现役组合151/156通过，5失败与未加补丁基线一致，新增0。Edge邮件左右布局及真实重测/聊天日志动态增长、背景/Esc保持、×取消和重新查看轨迹通过；完整IO在产品终态trace返回后展示。原910/148/128历史文件及配置/旧聊天SHA保持，三产品PID与源码/静态保持。局部覆盖SHA和两阶段发布回执见audit/20261118-media-retest-dialog/README.md；install.py均已消费，禁止重放。推送回执见同目录delivery.json。

## 2026-11-18｜ATM邮件、Hard及官方地址已发布100并完成smoke

本机先提交ed74c7b，再同步100三产品8191/8291/8294及三测评8772/8872/8874；后续GT预览20cfede、来源导出eddab4d和独立产品构建40365bb均先本机commit再发布。共同基版为ed74c7b+100-atm-sources，局部覆盖SHA单列，原运行适配保留。最终产品PID339845/354041/359960，测评PID447003/447073/447085，六服务健康且测评空闲。

完整题包已同步并注册三个catalog：3759图/533视频/6742邮件；相册“ATM-Bench 主集 / Hard · 图视频与邮件”，atm-bench-hard为31题，atm-bench-hard-email为涉邮件8题，atm-bench-email为381题。Hard使用完整资料库。官方main1013保留一处答案/证据ID冲突，另列atm-bench-validated的1012题，不猜改原题。11084文件SHA及4292官方媒体原件对照通过，原图视频独立副本嵌地址，导入优先读取。

三产品均完成6742邮件预检、隔离scope导入4封及幂等复用、text_ann非空、官方地址读取。8874真实5题执行/评分及两种导出验收通过：邮件2题QS50%，Hard3题QS54.1667%；仅功能小样，不是官方全量成绩。Cairo漏算吉萨住宿、酒店题未识别“第二家”，Fancett照片交付全中但未检索邮件，原回答与失分保留。页面已核邮件原文、三阶段来源指标、Hard三图GT及产品导入入口。首轮导出漏字段已修，继承原2题答卷继续，未重跑。

三库备份后0034迁移；原903/148/83份历史结果大小/mtime、19份保护配置/聊天中的16份SHA及8291十条旧pending保持；三份runtime_connection仅更新产品版本，smoke后未再改配置。部署前WeMM8102已停，按原unit/模型/GPU0恢复PID353178，未切换主模型或重启BGE；8191 tokenizer沿用原侧车目录。独立产品前端保留VITE_LEGACY_LOCAL_AUTH=1，认证入口已实开通过。

本机543后端专项、41来源契约、108评分专项、806测评前端及新增组件、导出44项、GT预览5项和两端构建通过。mypy74处/30文件与原基线错误集合相同、新增0；产品31前端及11助手工具等既有失败保持，完整CI未全绿。发布与smoke单次脚本已消费，禁止重放；没有启动正式全量。推送回执及全部证据见audit/20261117-atm-sources-implementation/README.md、100-release/final-verification.json及delivery.json。

## 2026-11-17｜推理模式及启动栏开关已同步100

用户要求提交并同步100。本机前端66a0883及发布适配0608d54提交后，已更新三产品8191/8291/8294及三测评8772/8872/8874，并在空闲时重启。共同发布版本0608d54+100-reasoning；产品PID3352746/3352864/3352946，测评PID3353343/3353356/3353649。

前端开关与删除相册并排、默认开启；取消恢复普通模式工具/执行限制，产品持久执行器保留所选reasoning。保留8191的16K上下文合同、8291十条历史pending隔离、三测评原模型切换/鉴权适配及聊天跨版本修复。仅更新产品各8个、测评10个Python文件及两份共用静态目录；源码与37份发布文件逐项SHA通过。

377项本机发布组合、8291/8294各8项执行器回归通过；本轮前端806项/构建通过。六服务真实健康/版本与三个在线OpenAPI默认值通过；三个真实页面开关可见，8872默认开启及切换通过。903/148/83份历史结果大小/mtime保持，19份配置/聊天中仅三份当前runtime_connection更新产品版本，其余SHA保持；三库五张核心表数量、旧pending完整行SHA保持。无新增真实Agent/Judge请求。

服务器原目录继续使用，模型和数据路径保持；未启动或切换模型。审计audit/20261117-reasoning-100-release/README.md及acceptance.json/live-api-verification.json。install.py已经执行，禁止重放。验收后按既定顺序push，最终上游回执接delivery.json。

## 2026-11-17｜推理模式100配套发布准备

用户明确要求提交并同步100。前端66a0883已提交；核100三测评空闲、三产品无新任务，8291保留十条隔离旧pending。现役源码与b2030e1及已提交运行补丁、a730335聊天修复逐文件一致。
已在本机重建最新源码加8191/8291/8772既有运行适配：377项组合专项、8291/8294各8项执行器回归全部通过；前端806项与类型/构建沿用本轮已验版本。
发布资产在deploy/photobench/20261117-reasoning-100，先提交后同步；仅更新产品各8个、测评10个Python文件及测评静态构建。版本更新当前配置，旧run/聊天快照保持；99zz最后追加测评版本覆盖。实际发布结果接后续回执，单次install.py不得重放。

## 2026-11-17｜推理模式开关移到启动栏

按用户截图，将「开启推理模式」移至启动栏右侧，与「完成后删除相册」并排，采用同尺寸边框复选框，开启为蓝色。默认开启，取消时通过已有 reasoning=false 请求恢复普通系统执行限制；运行期间锁定。full 显示两个开关，reuse 显示推理开关，build 隐藏推理开关。窄屏将开关组放到启动按钮下方，保留换行。

测评前端67文件/806项通过，类型与生产构建通过；lint成功、17条既有警告。Edge真实页面已核默认/切换、桌面及390px窄屏布局。此次为本机前端修改与提交；未同步服务器或push。100尚需将此前133434f的产品/测评后端配套发布，才能提供实际可用的新模式开关；后续按本地commit→服务器验收→push执行。

审计：`audit/20261117-reasoning-toggle-placement/README.md`。本次无真实Agent/Judge调用。

## 2026-11-17｜聊天跨产品升级修复已发布三个测评

已确认8874旧会话冻结f864868、8772两条旧会话冻结1c7ecde+100-local，产品已b2030e1；
8872无已有聊天。新提问按当前产品实际版本准备并逐回合保存快照，原创建快照和历史回合保持；
正式测评/续跑及其余冻结配置继续校验，版本错误显示expected/actual。

本地源码a730335，215项本地及24项发布组合回归通过，ruff/格式/OpenAPI/模块与能力检查通过。
只同步两个源码文件到b2030e1加原运行适配，三测评空闲重启为8772/PID3171616、8872/PID3171627、8874/PID3171932；
版本标记a730335+b2030e1-chat-hotfix。19份配置/聊天SHA、历史结果大小/mtime及三个产品PID保持；
重启运行锁按预期变化，8291十条旧pending未执行。三个端口真实诊断+隔离会话副本模拟回合通过，新增真实生成/Judge0。

用户可刷新后主动发送上一条问题，原失败请求没有重放。133434f推理模式仍待配套发布。
审计：audit/20261117-chat-revision-fix/README.md；发布资产：deploy/photobench/20261117-chat-revision/。
首轮版本覆盖顺序及锁检查已修正，只读最终验收通过；两份单次部署脚本禁止重放。
本轮验收后已快进push至upstream/feature/photobench-evaluation，最终上游核对见审计delivery.json。


## 2026-11-17｜聊天跨产品升级版本校验修复

100三组当前产品/测评均b2030e1。8874旧会话要求f864868，主动追问在模型准备时被拦；
8772两条旧会话仍要求1c7ecde+100-local，同样受影响；8872无聊天记录但共用校验实现。
聊天每次主动提问从该会话产品地址读取实际版本，按本次快照校验并逐轮保存。
创建快照及历史回合保持；重启恢复只对账已发送请求，正式测评/续跑继续严格冻结。
版本错误补充expected/actual；其余产品设置和嵌入配置继续校验。

215项本地交互/执行器/任务回归、发布组合24项通过；ruff与OpenAPI/能力登记检查通过。
服务器已发布的8772运行适配也被8872/8874使用，SHA与已提交补丁重建完全一致。
局部发布基于b2030e1加该适配及本轮补丁，仅两个源码文件，推理模式133434f仍待配套发布。
发布资产 `deploy/photobench/20261117-chat-revision/`；先本机commit，再同步三个测评并验收。
远端实际结果见工作区 `audit/20261117-chat-revision-fix/README.md`，本条发布状态待回执补齐。


## 2026-11-17｜测评默认推理开关已在本机完成

用户要求测评接口增加默认开启的推理模式，并放开测评限制。整套 full/reuse、单题重测及聊天
接入 `reasoning` 布尔值和前端开关；开启后全工具、五类调用次数不限，执行墙钟至少3600秒，
测评默认等待3660秒。关闭采用普通模式；原生模型thinking设置、召回宽度、交付和上下文配置沿用现状。

修复下文psh合并记录中的后台执行器丢失模式问题：模式存入trace并从数据库恢复，
启动失败也保留；相同幂等键换模式返回409。云端模型的角色/历史/评审/压缩设置保留。
续跑、内存画像重放继承原模式，历史缺字段按普通模式；新重测默认开启，聊天可逐轮切换并保存。

最终377项专项、测评前端805项、两端类型与构建通过；ruff、11条分层契约及OpenAPI/地图通过。
全仓一轮4192通过/20失败、产品前端155通过/31失败，失败集合与既有基线一致；mypy74处错误内容一致。
既有格式/两项端口可达性仍失败，完整CI未通过；本轮覆盖率89.37%，分母与旧日志不同，不作增量比较。
完整CI后补的启动失败和重放模式断言均在最终377项中复验。

当前仅本机修改验证并提交，100仍为上次发布b2030e1；未SSH、部署、push或发起真实QA/Judge。
后续发布须配套更新产品与测评后端。实现见 `docs/refactor/2026-11-17-evaluation-reasoning.md`，
证据见工作区 `audit/20261117-evaluation-reasoning/README.md`。

## 2026-11-17｜psh集成版100发布完成

本机64d7348后，运行适配先验证并提交b2030e1，再发布100三产品8191/8291/8294及三测评8772/8872/8874。
完整源码释放于/home/realmagic/xy/releases/psh-b2030e1-100-20261117及8191/8291/8772后缀目录；
所有测评使用已验证8772公共运行适配，产品8191保留上下文/诊断、8291隔离十条历史pending。
活动测评配置为/home/realmagic/xy/deploy/20261117-psh-release/runtime-config各端口，更新产品版本标识；原配置及数据/结果路径保持。

三真实数据库副本迁移幂等、正式0033升级、远端邮件4专项、六服务1474源码/静态文件SHA与页面资源、共享语音真实样例识别通过。
原五树4360文件、285配置/核心结果及五张核心表原列行SHA保持，十条旧pending未执行；无新建真实QA/Judge，健康诊断包含模型探测。
本地组合8772的161项通过，产品88项通过/3项既有嵌入连接失败，独立上下文/历史隔离认领通过。
共享SenseVoice8107/PID2642591新启；原WeMM8102恢复既有unit/GPU0/PID2617162。新环境仅加sherpa-onnx1.12.40，引用旧环境，原venv必须保留。

产品PID8191=2632234、8291=2621118、8294=2618666；测评PID8772=2632672、8872=2621453、8874=2619074。
8291/8872转用户systemd管理并启用。8874模型健康，8772原18106上游429、8872原8100无监听；模型选择保持。
三个测评均空闲；本轮未push。完整ATM邮件GT/评分与上游reasoning持久执行器问题继续待办。
数据库备份在部署根backup各产品端口，约7GiB，/home剩9.4GiB。所有单次发布脚本禁止重放。
审计：/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261117-psh-100-release/README.md。

## 2026-11-17｜本机测评分支合入 psh

用户在侧聊授权本地合并。合并前为 `feature/photobench-evaluation@fcbef3b`，工作树干净；
本次合入 `upstream/psh@a5daf5192fecf9059a6e922f41d5e279241eec53`，包含
`upstream/main@28ba9e6d5b58a9068224e0f52d4e175ef7f28bb0`，main 到 psh 差异为 0/1。
邮件原文导入及回读、共享语音服务、云端模型角色配置和推理开关代码均已集成，
原有单题重测、聊天、跨相册硬链接共享与完整轨迹保留。本轮仅本地集成，服务器发布和 push 待后续安排。

双方占用 0032：保留主线 `0032_text_sources.sql`，流水线回执移至 `0033_pipeline_receipts.sql`。
按实际表结构兼容已发布的旧 0032 回执记录，原版本记录和时间保持；新旧两条真实 Git 快照所建数据库
升级、重复执行及原表记录核验通过，另有 7 种历史基线回归。
新增邮件契约测试改查 `text_vector_repository`，对应此前已修复的文本/视觉分表；
补核同正文不同邮件 ID、不同相册分别建记录，硬链接共用且原文可下载。

专项 119 项通过，涵盖迁移、共享媒体、邮件导入/回读、模型配置、单题重测和聊天；
PhotoBench 前端 803 项与类型/lint/构建通过，两端前端构建通过。
完整 CI 首轮为4168通过/22失败；其中1项是测试子进程未指定当前源码路径，1项是上述
新增邮件测试查错表，均已在最终专项复验通过。余20项在fcbef3b逐项复现。
产品前端155通过/31失败，与psh完全同集合；原分支157通过/29失败，新增2项来自共享ASR变更。
全量mypy为74处（原分支71、psh111），按路径和错误内容比对未新增两边都没有的错误。
覆盖率78.70%低于85%；既有格式及两项端口可达性仍失败，完整CI未通过。
详细日志及两个分支对照见工作区审计 `audit/20261117-psh-merge/README.md`。
模块地图、能力登记、两份 OpenAPI 和 11 条分层契约通过；推理字段 OpenAPI 已同步。

已知上游问题：推理开关只传入请求阶段的 RunTurn 构造，持久执行器重新构造默认 RunTurn，
未保存或恢复 reasoning，因此当前实际执行仍使用默认模式；本次保留上游行为，未扩展修复范围。
直接构造推理模式还会覆盖 cloud profile 的预算；全工具说明仍偏照片/中文，邮件核验只取最近两段原文。
完整 ATM 邮件题包接入、邮件引用评分与界面展示仍待实施，不等于原文导入通路已覆盖全套测评。

## 2026-11-17｜单题重测与聊天已发布100三实例

新增单题重测与原题模型比较、相册/模型选择的聊天页签；题库搜索、标准答案/两类GT对照、候选/交付媒体及完整轨迹接入。多轮题完整执行，GT不进入Agent请求，历史答卷和总分保留。会话独立持久化，取消/重启按产品真实回合对账；模型准备与测评共享占用。

本机实现a41a312，版本独立标记54c5401，题库定向校验330d209，旧ATM请求适配142490b，最终选题加载修正92a82c0。所有修改本地验证并commit后同步。1008772/8872/8874均已更新并空闲重启，最终测评版本92a82c0，PID847057/848012/848367；原产品PID与配置保持。保留各实例已有模型管理/相册匹配/持久化/报表/轨迹覆盖层，31个源码文件及前端构建逐文件SHA核验通过。测评版本通过PHOTOBENCH_BUILD_REVISION独立记录。

本地PhotoBench后端全套、前端67文件/803项、14项交互后端及2项HTTP通过；三组合实际独立导入，各14后端/5页面测试及类型构建通过。make -k ci仍有同062ebab基线的71处mypy、两处端口可达性、旧格式/taxonomy问题；coverage缺sherpa_onnx，产品前端29项既有失败保持。模块地图、OpenAPI、分层契约、本轮ruff及新增关键文件mypy通过。

8772真实题库问答6候选/1交付、两类GT/完整轨迹和图片加载通过；自由聊天连续两问同conversation、刷新及重启恢复通过。8874真实自由聊天及显式Qwen3.7 Plus单题run20261117-125242-retest-d219e575已completed，1/1评分成功，原题比较/查看轨迹/返回原任务通过。8872模型8100离线，仅验聊天/模型/选题入口，需选择可用模型端点；8291的10条旧pending保持。

本轮验收已结束，三个测评active-work为空、产品无running；原242/22/18份配置和核心历史结果SHA保持。产品代码与共享媒体发布仍另算。审计及最终上游回执：`/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261117-interactive-evaluation/README.md`、`upstream-verification.json`。组合可重建patch在deploy/photobench/20261117-interactive-100。四轮一次性部署脚本禁重放。

- 状态：本机实现完成；1008772/8872/8874已发布单题重测与聊天
- 创建：2026-11-16
- 最近更新：2026-11-17
- 相关任务：产品项目 T004、T005、T006

## 当前定义

在本机 `feature/photobench-evaluation` 集成最新主线及缓存分支功能，保留已有测评修复；
实现跨相册原始媒体共享，减少反复导入同一题集的磁盘占用。相册资产、权限和记忆独立。
轨迹展示改为调用节点与分源详情，保留已保存原文、逐步耗时及最新后端调用类型。
本机完成代码集成与验证；1008772/8872/8874现已发布测评交互功能，产品代码和历史测评数据保持。

## 当前状态

本机已合入psh/a5daf519（含main/28ba9e6），100三产品及三测评已发布0608d54+100-reasoning；推理模式持久执行、前端开关、聊天跨版本修复及原运行适配已上线。邮件通路与共享语音保持，完整ATM邮件测评仍待办。

主线合并提交 `b62b085`，第二父提交为 `2838a75`，已包含缓存分支 `f41237a`。
合并保留恢复请求与流水线超时、操作回执、图谱开关，以及 Katna 的线程安全处理。
迁移编号冲突按已发布表结构识别；11/16曾将流水线回执移至0032，本次合入邮件后改为0033，旧版本号记录保持。
共享存储及历史文件合并脚本已实现并验证，f8a830d 已推送上游同名分支。
轨迹节点、完整原文查看及 final_answer 实测计时已完成本机验证。edb271a 为功能提交，
7b81cdc 为样式提交；100 两端轨迹前端已局部发布。产品 final_answer 新计时代码未部署；轨迹、样式和部署记录现已推送上游同名分支。

## 需求与决策

- 同一 `media_dir` 中按 SHA256 组织共享内容，每个资产保留独立硬链接。
- 外部源文件独立；不复用跨相册的推理、记忆、图谱结果。派生视频文件仍独立。
- 通过操作系统链接数回收最后一份内容；文件锁协调多进程导入和删除。
- 旧数据按已登记哈希择机纳入共享；批量历史整理脚本默认只读。
- 不在远端直接开发，不干预正在运行的测评。
- 轨迹读取每次已保存输入及工具，debug/metrics/事件分源，未知字段和空值原样可查；
  相同上下文只折叠展示。后端只补终止动作计时和坏参数失败事件，不改模型请求与任务决策。

## 产物与验证

实现集中在 `apps/api/src/sentrix/infrastructure/media/storage.py`；导入通过仓储按哈希定位
已有原件，相册内去重规则保持。上传配额按设备号/inode 计算实际文件引用。
维护入口及边界见 `docs/runbooks/shared-media-storage.md`。
审计目录：`/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261116-shared-media-integration/`。
主线合并的 342 项专项测试通过。最终共享存储、迁移、导入与 SSE 兼容专项 104 项通过，
其中新增共享存储 17 项覆盖多进程、HTTP 上传/重试/配额/删除和真实 SQLite。
磁盘实测：8 MiB 相同原件导入 10 个独立相册，唯一原件仍为 8 MiB，节省 72 MiB；外部源独立。
PhotoBench 前端 787 项通过；产品前端 157 通过 / 29 失败，失败集合与合并基线相同；两者构建通过。
后端全量首轮 4124 通过 / 21 失败；随后复核修正一项新测试对批量执行器的调用假设，
剩余 20 失败全部在合并基线复现。该基线只覆盖同样的离线 conftest，生产代码保持 b62b085。
ruff、11 条分层契约、模块地图、能力登记、OpenAPI 和新增文件格式检查通过；新增六源文件
mypy 通过。全量 mypy 为 71 错误（基线 73），无新增错误；12 个既有格式问题保持。
模块级可达性通过，两个包各有一项既有端口方法可达性问题。完整 CI 尚未全绿；详见审计验证。

轨迹变更契约见 `docs/refactor/2026-11-16-trace-node-view.md`。
本轮 PhotoBench 前端 798 项、RunTurn 与事件投影 110 项通过；构建及 lint 通过，
改动后端 ruff/mypy、模块与能力登记检查通过。lint 有既有警告；后端格式检查保留
两文件共 4 处既有格式差异，本次新增代码符合格式。真实浏览器 12 项检查通过，
含历史 7 节点/10 事件、整题字段值一致、最新后端 125ms 交付计时及手机无横向溢出。
审计目录：`/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261116-trace-node-implementation/`。

## 坑点与已知问题

- 同事的缓存分支优化模型工具和槽位，原先没有实现跨相册磁盘复用。
- 缓存分支默认允许两次搜索，集成会影响未来测评条件；历史成绩与原部署保持。
- 先前核查发现缓存分支的超额并发槽位租约边界问题，本次尚未修改该机制。
- 全量 mypy 和产品前端有既有失败，必须记录本轮与合并基线的对照，不宣称全量通过。
- 真实语音模型与 GPU 模型运行未包含在本轮离线回归中。

## TODO 与接手说明

100三产品与三测评已发布b2030e1，跨相册共享从新导入起生效。后续完整ATM邮件测评与上游推理开关修复另行实施；部署先核对目标实例根、运行状态及
未提交改动，不得重放旧部署/恢复脚本。真实历史数据整理须先运行只读报告，再在维护窗口应用。
20 项后端既有失败涉及工具精简后的旧断言、启动探测隔离、健康探针、投影与可达性等；
产品前端 29 项和全量类型/格式旧问题列在 audit/verification.json，不混称本次功能验证通过。

## 工作日志

### 2026-11-17｜按用户要求推送上游分支

已将 edb271a 轨迹功能、7b81cdc 样式及 a56086b 部署记录正常快进推送至
`upstream/feature/photobench-evaluation`。仓库为 `ysh12304124/sentrix-home-web-2.0`；
未改 main，服务器发布范围沿上次记录保持。

### 2026-11-17｜100两端轨迹界面已发布并重启

本机先提交7b81cdc，后同步11源文件及3构建文件；沿100原前端快照构建，保留远端覆盖层。
8872 PID3734160→1207798；8874 PID3715338→1207818。187/176份配置、后端和核心结果SHA、
环境哈希及20个其他监听进程保持，历史run数量6/4保持；两端空闲、systemd无异常重启。
组合版778测试、构建与两端真实历史题浏览器验证通过，节点、各步耗时和新页签样式生效。
正式功能仅轨迹前端；产品计时/共享存储未发布。审计见20261116-trace-controls-deploy/README.md。


### 2026-11-16｜轨迹页签样式与100界面发布准备

轨迹视图和详情页签改为圆角分段按钮，选中态、悬停和键盘焦点统一；尊重减少动画偏好。
截图中的历史/脚本切换仅用于验收，预览复用正式样式，不将测试数据入口加入产品。
本机完整构建与 lint 通过（保留既有警告），真实浏览器 13 项核验通过。
100 的 8872/8874 当前均空闲，源码树一致，整体仍 a7bb484 加既有界面覆盖层。
在该源码快照合入 11 个正式轨迹文件，本机 778 项测试和构建通过。
发布计划仅合入已提交的轨迹界面源码和本机构建产物，保留远端基线其余前后端、配置和历史。
产品 run_turn.py、跨相册存储及主线其他功能不在此次部署范围。
审计：`/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261116-trace-controls-deploy/`。

### 2026-11-16｜轨迹节点实现与每步计时

QA、错误分析与对比页共用分源详情。按最新 main 调用字段展示，保留重复输入、每次
失败重试与原始事件；模型/工具自身时长、TTFT 和已有拆分保持。final_answer 交付动作
补实测时长，坏参数原串和失败原因落事件；旧记录不补零。798 前端与 110 后端专项、
构建、ruff/mypy、浏览器 12 项核验通过。未访问服务器、触发真实模型或改历史数据。

### 2026-11-16｜授权集成主线并实现磁盘共享

最新主线经 Git 拉取至本机，已完成合并冲突和数据库升级验证。跨相册硬链接共享、
上传计费及最后引用回收实现完成。最终新增 17 项 / 相关 104 项通过，磁盘复用实测通过，
既有失败已与合并基线逐项对照；未新增模型推理调用、远端操作或真实历史数据迁移。


### 2026-11-19｜有限预算发布与续评授权

用户明确要求停止长尾并重启使修改生效后续评，取代11/18方案的现役预算冻结约束。23:50后核Q4 3ece8e/92题、Qwen211c0d/246题均worker运行，各4turn；已单次取消两精确run并取消对应旧wake/watch。现两测评active-work为空、产品目标scope无活动turn，导入后处理空闲；10个11/10旧pending均已cancel_requested，不改历史。两产品受影响源码SHA与本机HEAD基线相同。

本机正验证reasoning-bounded-v1：真实模型发送含底层重试与工具VLM共用100，工具600中搜索100、其他500，收尾额度在上限内；失败/回放/无效工具均消耗准入，推理分支移除连续失败工具；同turn事件账本恢复计数。普通模式行为保持。需本地验证commit→同步100验收→push。仅1008291/8294及8872/8874，保持8772/8191与模型进程；新resume先新wake，保存intent/response及映射；保留原scope/答卷/有效分/失败史、QA4/3660、reasoning/graph及冻结Judge；预算变更分段记录。完整轨迹存储拆分/节点懒加载待后续，不冒充本次已实现。证据在产品项目audit/20261118-reasoning-bounds-release/。

### 2026-11-19｜完整懒加载实现与发布验证

本轮隔离树codex/q4-trace-quarantine-20261119已完成格式3内容引用/分块存储、增量保存与已提交轨迹释放，概览/题页/单题轻读，节点50条分页、内容256KiB内分块，Judge请求按需读取，同版本trace/SFT流式导出及显式旧存档迁移。后端1692项通过；前端832项通过，1项ChatView失败已在e24f8fb基线复现，专项40项和构建通过。真实含18条异常轨迹的101题迁移峰值RSS1.23GB，48读/4写及导出压测进行中。审计在产品项目audit/20261119-full-lazy-results；新发布脚本deploy/photobench/20261119-full-lazy，不执行旧脚本。当前线上仍fcb32bd，尚未声明新版本已上线。待压测验收后按已授权流程停两精确run，空闲后迁移和切8872/8874，先新wake再原scope续评。

大预算v2复测已登记并启动：wake993ff352-d4db-477b-8ded-e02619c05fce；回执与实际run见v2-large-rerun/launch-registration.json。2并发到8暂停，有限v2原wake64799a78保持。候选部署代码及交接已push6be37684，原v1不扩大。

恢复监控已登记：limited wake11d5f1f1-1668-4c47-a3ca-97939db08ce3、large wakea375e19f-e64a-4218-842e-d576c5553660，只读attach原run至83或异常。原f4ff2b2c/c9804024已处理，若迟到回调按reconciled.json核对，不再重挂。见priority-monitor-recovery-registration.json。

## 2026-11-27｜历史Doubao高分与当前Flash代码复核


- 11/27历史74.41%核查：当前334产品源333同，仅晚期压缩修复不同且未新增历史有效分；三评分提示词SHA一致/native_v2，纠正“协议不同”为裁判模型不同。当前大组共同61题旧豆包69.95%/Flash52.46%仍有差距，原因待同裁判扩大配对；见T006及historical75-code-comparison。

详细报告：`/Users/jzousz/Documents/ChatGPT/产品项目/audit/20261126-flash-agent-candidates/doubao-code-flash-memory-direct/full-1013/historical75-code-comparison/RESULTS.md`。本轮只读取证；同16同裁判旧相册Doubao46.67%/Flash大40%，新Flash相册53.33%且相册不同，不据此判断全量排名。保持既有128K排空及重跑范围授权，不热改压缩逻辑。

- 11/27双组128K已生效（有限02:41:45、大03:22:36），16K边界89/81题；原run/evalPID与16QA/2Judge保持。正式retest须全量终态后按逐题错误补，313K异常不重跑；见T006/context-128k验收与补跑计划。

- 11/27新版条件融合全1013主聊独立状态监控已登记wake37f2639a-7ae3-4918-a8aa-036d6e76a468：8883/8303 run c726ac、bc736153、16QA；服务器后处理PID1338702/2Judge，首核41处理/40分QS77.5%。仅短状态留本机，不下载轨迹答卷原包；完成/QA异常/评分异常/进程退出通知。评分protocol实际18148入口，直连说法仅QA已知，待核评分路径；不重复侧聊5761f896或业务。

- 11/27 09:41原Planner大组评分中断已发现并恢复：旧follow进程85599消失、04:19停434分QS53.0607%，无terminal/错误，确切退出原因未知。恢复baseline-follow-2-large逐SHA复用434成功/97批，507已答缺73，各2Judge已实际评分；wake835d03f6，QA0，15点截止保持。旧344c03b8等待记录失联不当作活跃评分，见audit。

- 11/27原大组Judge恢复2已核：新增26有效累计460/QS53.1361%；开放题953fad7c返回说明文字+缺accuracy的JSON被严格拒收，失败原包保留。恢复3复用全部460分，只续47缺分，2并发已实际运行，wake5c4080bf-7b33-4e17-877d-07bc8e775cde；835d回调已reconciled，QA0/协议不改。

- 11/27 10:02云端Flash返回HTTP400 Arrearage（欠费/账户状态），新版Judge48分QS77.0833%后needs_review，旧代码128K有限319分/大233分Judge同错退出；QA当时仍运行。已仅将4条活动全量dispatch-control的pause_after_completed设1，保在飞/原run/并发，原值逐组保存在服务器arrearage-pause-20261127.json，未取消/部署/重评。需账户恢复后核一次请求，再按missing恢复Judge及原dispatch；不盲重试。主聊37f监控已reconciled，不将QA running当模型健康；详见main-thread-monitor/arrearage-pause-receipt.json。

- 11/27原Planner大预算恢复3回调已核：新增51有效、累计511分QS53.7038%，旧460及全部状态SHA/对象保持；末两Judge明确HTTP400 Arrearage，active0。5c4080bf已reconciled；等待账户恢复，不再启动恢复循环，之后只续缺分并按既存暂停回执恢复dispatch。

- 11/27用户充值后改为先固定83代表验证、再续全量，优先旧代码自身相册有限/大组及新版融合。现场三个dispatch_paused均true，保持停派；83覆盖分别27处理25分/24处理23分/77处理48分。新版有限独立83已齐QS59.6386%（原37.3494%，23改善4退化），记录Token19351792比原+13.66%，原包完整核验仍pending。先补已有代表缺分和缺题，统一窗口/同UUID后报结论；本轮未重启QA/Judge，不自动恢复1013。详见representative83-priority-20261127/status-and-plan.json。

- 11/27用户确认先跑三个版本同83；服务器representative83-priority-20261127/PID1467263已启动仅已答缺分补评，旧319/233/48成功复用，新目标3/1/30各2Judge直连，全部证据留100。helper65bade91本机Ruffcompile/提交push/远端SHA过；QA缺题尚待安全定向补齐，原全量保持暂停。评分终态wake493a010e-b4f0-49ba-8700-763927759d91后接续缺QA，不能把本阶段补分当83全部完成。

- 11/27代表83已答补分完成：有限28有效QS39.2857%、旧代码大24有效50%、融合78有效50%另4无答卷timeout，范围未齐不排名。旧代码缺55/59已用独立评测结果目录v7实际各16QA/128K/原预算启动，PID1490946/1490947，完成接各2直连Flash Judge；wake4402ee55-0f6c-4fa6-870b-b601982c464e。融合最后1题留原在飞进程，不重复派；全1013仍pause1。helper23604ad3已push/SHA验。v4预检默认进程适配误停空闲8305/8306、QA0，已恢复原systemd配置且DB/cache保持；v7继承注册适配。完整证据仅留100，详见representative83-priority-20261127回调验收。

- 11/27用户催立即评分后已启用代表题持续Judge：各2并发、直连关思考/native_v2，PID1675407/1675408；现场已新增有效分有限7/大13（合旧至少35/37）。各judge目录由新进程预占，原QA完成后mkdir FileExistsError为已知评分交接，不能据原QA观察回调重复发题/评分。新wakec530d34d-8601-49d1-8c7d-2d45bd824941；原4402仍可能收到交接退出。源码fcf4dc1e已push/SHA验，完整原包留100，全量仍暂停。

- 11/27持续Judge有限因batch14 Invalid Judge checks停评；原30成功保持，独立judge-recovery-1/PID1721166已新增1分（本补测31，总代表59），大组仍原进程本补测25分（总49）。协议不改，源码0564e282已push，waked19304ca-4937-4ee2-88e5-c20139c41ca8；c530回调reconciled，仅缺分恢复。

- 11/27用户经侧聊授权融合83中24账户错误题定向重跑：原input中24答案含Access denied/overdue-payment/good standing且原分均0，selection保存逐题定义/答案SHA与源input/scoreSHA。真实云端单次探测成功、产品active0后启动独立fusion83-account-retry-20261127，QA1772467/runrepresentative83-fusion-1795754987，现场16running；持续Judge1773249各2直连关思考native_v2，wake9091ebfd-2c48-4c47-bab7-b148b2830a9f。业务bc736153/128K/100600/相册保持，原答案分全保留，其余15零分/4timeout/1缺答不重跑。全部大证据留100，仅短状态本机。helper910ccdf8已push/SHA424319ae验，完成以新24替换配对另存，原全量继续暂停。


### 2026-11-27｜代表83题失败计分口径更新
用户明确：模型找不到答案、耗尽预算或到时未交卷，应按答错计入主成绩。主报告按已测题含执行失败计分，另报有答卷有效Judge均分；待测题不提前计0，账户故障独立标记并沿既有授权定向恢复，保留原评分。现场只读核实补题limited5 timeout：4题assistant turn超过3660秒，1题POST ReadTimeout outcome unknown；large8题均assistant turn超过3660秒。仅有超时错误不足以断言一直搜索未果，具体轨迹根因待服务器核验。当前limited83已测/78有效/33分：端到端33/83=39.7590%，有答卷33/78=42.3077%；large80已测/72有效/34分：当前34/80=42.5%，另3待测，不能报最终83分。原Judge状态保持，不伪造Judge0分记录。


### 2026-11-27 13:58｜旧代码同83双预算答题评分结束
两组补题QA与持续Judge均终态completed_with_errors/completed，成功旧分复用。合83有限78有效33分、5执行超时，主成绩33/83=39.7590%；大75有效34分、8执行超时，主成绩34/83=40.9639%。有答卷均分42.3077%/45.3333%，不能据净1题归因预算单因素。callback d19304ca已reconciled，禁止重派旧QA/评分。融合24账户故障定向重跑23评分12分，剩1；wake9091ebfd保持。新Judge原包核验/共同UUID配对/Token时延仍待服务器完成，全量暂停。


### 2026-11-27 14:02｜融合24账户故障题重跑评分全齐
QA24/24完成、同Flash native_v2有效24分=13一分11零分。按(qa_id,turn_index)核24均对应原78有效分内旧0分，替换后78有效总52分；13改善/0退化/11仍零，原答案/评分保留。含其余5无答卷计错，主成绩52/83=62.6506%；有答卷52/78=66.6667%。与旧代码有限33/83、大34/83分别高22.8916/21.6867个百分点；版本设置非严格单因素，需共同UUID/成本及原包服务器核验后给推荐。完整证据只留100，callback9091ebfd已reconciled；三组代表QA与评分均结束，全1013仍暂停，不自动续跑。


### 2026-11-27｜需求002/005代表指标阶段汇总
用户要求先统计可得指标并整理近期进展。已产出候选audit/requirements-002-005-progress-20261127/近期进展与指标.md及view-recorded-summary.json；无需新QA/Judge。原有限与融合有限按已有83工具记录去重：成功含图HTTP200回看70→129次、覆盖35→59题（42.17→71.08%）；缺失status5/4次不作为正式派发成功。预算最终stop_code模型40→20、工具2→6，Token17026623→19351792（后者完整原包待核），质量37.35→59.64%。VIEW01完整派发、VIEW03独立视觉事实审查、全工具分类、正式排队到交付COST04及新增组原包/成本待补；旧wall_clock均值包含失败不冒充正式时延。报告区分记录统计与原包审计，不结项002/005，不自动续全量。


### 2026-11-27｜进展报告版本范围调整
用户要求Planner有限v2及Planner大预算改进版（v6）作为调试版本移出对外概要与表格，不作额外说明。已更新requirements-002-005-progress-20261127/近期进展与指标.md，保留原Planner双预算、旧Doubao代码双预算、条件融合双预算六组。历史证据保留。


### 2026-11-27｜旧代码同83最终统计补齐
旧Doubao代码由Flash答题、复用Flash自身相册的双预算83题，已从产品SQLite补回超时执行事件并在服务器核原包。本机仅保存old-code83-final-summary.json。有限82产品执行+1提交失败，HTTP1210（1208成功/2返回400）、usage Token16415096；大83执行，HTTP1854（1850成功/1返回400/3传输无响应）、usage Token38459607，3传输失败无usage明确单列。实际工具派发1284/1912，回看派发100/115，成功含图90/106，覆盖48/83及44/83；最终模型预算终止39/1、工具2/0。更新近期进展与指标.md，撤去旧部分轨迹下界及缺超时轨迹表述。有限1提交失败没有产品记录，不能虚构消耗；VIEW03独立审查、正式时延等仍未验收。无新增QA/Judge，全量保持暂停。


### 2026-11-27｜六组83题回看图派发统计补齐
已按服务器产品tool_call_id合并model_action与结果事件，补齐Planner有限/大预算及融合有限/大预算各83条执行记录。回看派发89/156/137/133次，成功含图70/143/129/131次，覆盖35/46/59/61题。融合大组严格以24重跑新答案替换原对应项，与质量52/83版本一致。需求002表已含六组，无空列；新汇总view83-four-groups-final-summary.json仅短数据，本机未下载答案/轨迹/原包，未发模型请求，全量暂停。


### 2026-11-27｜六组83题预算及成本表补齐
补入融合大预算最终83题：模型/工具/搜索限额终止均0，HTTP1392、工具实际派发1547、usage Token34390728、本地PromptTooLong146；包含24账户错误题重跑后的选定新答案，旧尝试另存不叠加。统一六组实际工具派发1284/1912/1236/2851/1251/1547，删除旧结果条数一行，修正融合有限对Planner有限工具变化为+1.21%。Planner大预算Token仍使用既有原包验收105456493，未用产品DB少2条记录的105306769覆盖。成本原包核验状态与最终汇总区分，未新发QA/Judge，未恢复全量。证据cost83-four-groups-final-summary.json；文档两表均六列齐全。

- 2026-11-27：用户要求对外名称统一为“本周基于规划器改进版”，近期进展与指标.md正文、表格及概要已替换原名称，数据及历史证据路径保持。

### 2026-11-27｜周二最初Flash版本澄清
用户指11/24晚初版，不是后续bc。启动回执锁定e6294735，22:15仅建库/QA0；该源码run_turn.py1077已调用Planner，goal_planner.py至30c无差异。4aa仅实验接线/记录等，不能称新增Planner。正式双预算QA11/26 02:53才启动。详细证据见产品audit/20261126-flash-dual-baseline-plan/版本关系与结果复用说明.md。现有任务不调整。

### 2026-11-27｜改派本周原基线大预算16并发
11/27用户改派：上周基线有限组独立续跑PID2131198已SIGSTOP停派，8305在飞自然完成，不能自动SIGCONT。改续本周原基线大预算30c/f6ebb1，继承519答/511完整有效分，仅缺494题独立16QA，run full-continue-planner-large-1795770140，QA2234599/Judge2234604各2。8297排空后仅workers4→16，原run继续停派，其他三组保持。新有效wake9bce32a7-b452-4821-9349-4c8765cc7c24；32556仅暂停状态检查时序错误已接续，勿重放。完整证据留100/planner-large-continue16-20261127。
暂停进程内存与产品DB保留；后续必须接收已结束在飞题的GET证据，不能重答。停止源组已答评分可继续补缺。业务源码保持，ops本机提交b127b5c2/1ccb3ac0/500b61d9，2测试/Ruff/compile通过。服务器一次环境覆盖顺序已现场纠正并回收到本机源码；原始失败回执保留。

## 2026-11-27 17:23｜四组全量质量与异常只读核查

服务器 quality-review 快照（各组17:22:36—17:22:51）：原Planner大528处理/528分，均53.3004%；上周大403处理/346分57.7794%，另57无答卷超时计错后49.6071%；改进有限129/129均63.9535%；改进大122处理/114分71.0526%，另8超时计错后66.3934%。无已答待评分。正常交付（终态answered/answered_with_gap且无账户/连接错误）分别424题63.5439%、220题86.3258%、119题67.6471%、107题75.7009%，该条件子集不能替代主成绩或跨不同题集做因果比较。

账户错误：上周大22题最终答案含账户故障，另2题终态model_error含账户故障，共24应定向补跑；另1题出现账户故障后正常回答得1分，无需重跑。本周原Planner大8题最终账户故障全0，应定向补跑。上周大另3题模型接口read operation timed out，均0，属于接口超时候选；不是3660秒题目墙钟超时。原Planner另1重复工具400、2内容审核400属请求/策略错误，不能称账户宕机。本次只检查未发QA/Judge，未更改业务。当前改进两组未检出账户/连接故障；改进大旧24题重跑已替换，不再重复。

上下文错误与预算/墙钟分别列：PromptTooLong历史警告不能全认定最终失败，旧16K恢复范围须逐末次错误继续核定；超过128K异常按用户要求计错不重跑。完整逐题证据仅在100/planner-large-continue16-20261127/quality-review，live_quality_review.py提交7c9a0dac，本机/服务器SHA ab3e36590e2e71d0323ce9951436a8009d1bee9de825d2b1891d1a8b2c0de220一致。工具Ruff通过。保所有活动任务。

## 2026-11-27 17:32｜仅8账户故障题授权补跑

用户确认本周原Planner大预算8道账户故障题定向重跑。已核此前24账户题重跑仅属改进大组，已作为其新来源替换；上周基线大组24账户+3接口读取超时仍保原结果，无本次新增补跑授权。原Planner8题严格取quality-review最终账户错误且原分0清单，定义SHA冻结，独立run account-retry-planner-1795771874，PID2287762，服务器planner-account8-retry-20261127。独立QA2，共享8297产品workers16，128K100/600冻结，原全量2234599及Judge2234604保持；QA后原native_v2关思考Flash直连Judge2，新版本单存不覆盖旧分。helper3ce3b4ef，Ruff/compile过，本机远端SHA b732123b30b7250883a43bb11bd9539b4e38731362cf8fb27d541f6979284c0c一致。主聊wake401de319-a0b4-4e16-b04f-393baf9fd791已登记，健康queue；本机只短状态audit/planner-account8-retry-20261127。回调先核阶段，仅补missing；成功后汇总和reviewer须显式接新来源，尚未替换。不要重放launch或原QA。

## 2026-11-27 17:35｜上周大预算27服务故障题定向补跑

用户授权上周基线大预算24账户故障+3接口读取超时共27题补跑。服务器baseline-account27-retry-20261127，run baseline-account27-retry-20261127-1795772046，PID2293175，首次状态pending/存活/0已处理；独立QA2共享8306总16workers，原全量继续，100/600128K/原代码相册冻结。新答案后接Flash关思考native_v2直连Judge2；原答案轨迹分保留，完成后需显式接新版本汇总，未替换前不能报已替换。selection27严格核（账户22最终+2终止model_error，读取超时3），helperdcf94bb2本机Ruff/compile通过/已提交，远端SHA7302cd7c9ea3f218cdb0443a49bfac681b32530ea8801948aa8f06d4003bcd15一致。wakecd97a2d3-946d-4bce-bcf2-2790e3a86450健康queue已登记，短状态audit/baseline-account27-retry-20261127；完整文件仅100。原Planner8另wake401de319保持。禁止重放launch/QA，失败只续missing。

## 2026-11-27 17:37｜27题补跑答题前核验超时恢复

cd97回调已核真实failed_phase=model_deploy、10秒timed out，0QA派出/0新分；原失败目录完整保留。只调整独立helper实例的diagnostics等待10→60秒，fad25fd7/Ruffcompile通过，未改产品/全量配置。恢复目录baseline-account27-recovery1-20261127，复用原selection/snapshot逐字节，run baseline-account27-recovery1-20261127-1795772184/PID2297577，首核pending存活。SHA922093a61fe078667a32bb89a3ecf53850afbc290f67f2699b1846e7588f0ed4一致。新wake62dc50a5-76e5-4533-a2ba-c1c694f15299；旧cd97已reconciled不重放。QA2/产品16/后Judge2原协议保持，新结果尚未产出；完整证据仅100，回调先查实际阶段不把启动当答题已成功。

## 2026-11-27 18:11｜原Planner大预算持续评分格式失败恢复

9bce回调实际仅Judge退出：batch0029 atm-27041cfb-027a-4bde-8177-e506e2b153f9返回未满足boolean accuracy，原包/失败历史保留；QA2234599保持running/16，旧Judge2234604为Z。恢复仅评分目录planner-large-judge-recovery1-20261127，549成功结果及完整diagnostic合并复用，原QA结果软链只读接续，2Judge PID2363673。实际已新增2分，最新552处理/551有效，QA与Judge均活跃；原全量/相册/配置保持。helper58d78cc4 Ruff/compile通过，远端SHA18835a229141f040fe6a792b4d697fdc74df2037e15418b0d19be0680060c694一致；wake485a1495-ca0d-43c6-a186-e8085f2bce48健康queue。9bce已reconciled，不重放；原workerQA结束可能记录旧Judge needs_review，需以新评分目录为准。质量review后续须接新评分来源；全部完整文件留100。

## 2026-11-27 19:42｜原Planner8账户故障补跑验收并接汇总

401de319完成已核：8处理，7答卷7有效评分共4分，另atm-ea97b84e-2be5-4394-8b79-491320978eeb墙钟3660秒无答卷，按用户计错不重跑。旧8全0，新4改善4仍错，固定分母4/8=50%、有答卷4/7=57.1429%。7JudgeHTTP全200关思考温0/2048，6426Token；按responseID唯一、完整canonical请求/响应SHA、实际非排序序列化请求SHA、usage和时间核验，无新增审计请求。直连原包request/response结构与网关旧helper不同，finalize_account8已适配真实stream=false及格式，854b70fa通过Ruff，原文件不改。

服务器planner-account8-retry-20261127/accepted-version-overrides.json逐qa_id与原定义一致、旧分保留；live_quality_review df1a9f5f显式接恢复Judge和8新版本（含timeout移除旧评分置失败零），每题唯一计数。19:41:54快照原Planner614处理606有效325.0095238分，8无答卷计错后52.9331472%，有答卷53.6319346%，当前0已答待分，8旧账户故障已无。其它组快照上周大474/401分、改进有限227/227、改进大220/202，非本次8补跑对照。原QA/Judge继续，原Planner8回调已reconciled，勿重跑。上周27补跑继续原wake62dc；完整证据仅100。本次只验Judge原包，QA成本原包全核仍待，不宣称AgentHTTP已验。

## 2026-11-27｜改进版有限预算8→16并发切换中

用户明确授权本周基于规划器改进版有限预算改16QA，Judge保持2。服务器improved-limited-continue16-20261127已保存intent并SIGSTOP旧派题2131200，核STAT=T，8个在途自然执行；当前progress=draining/active8，尚未重启8304、尚未验证16生效。旧continuation已保存179条加继承来源，不能将179误报为总进度。

helper upgrade_improved16.py本机提交1e7732d0，Ruff/compile通过，本机远端SHA e98dea8f00fd599b7586692ff3c6c11927dbb5e0d18a5aee83064592aa76ec70一致。流程：全产品pending/running零两次→GET投影保存8份在途（不POST）→仅8304服务workers8改16→核diagnostics除workers外一致→合已有来源/有效分，独立续missing16QA/2Judge。原相册DB/cache不重建，其余任务保持。

主聊wake601f4141-0e16-4f31-a5fe-fce1068f6caa已启动控制器并监控完成/失败。本机只短状态。回调先查服务器progress/failure/launched以及worker日志和实际进程，已有intent禁止重放apply；失败按实际阶段续缺步骤，不能重复QA。切换后还须核继承+remaining=1013、唯一qa_id、旧分保持与Judge所有权，并给新全量注册独立终态监控、更新live_quality_review来源。当前旧全量watch对停止进程的状态可能过期，不可据旧目录声称仍8QA正常派发或16已生效。

## 2026-11-27｜改进有限16并发已生效并恢复持续评分

601f切换回调失败已定位为存储调用误用FileRunStore.write_snapshot；8在途全部排空并GET结果已保存，未重答。358cb5ab使用FileResultWriter和--resume-preserved仅续保存后阶段；8304空闲重启并核diagnostics仅workers8→16，其余冻结。新QA PID2660987/run full-continue-improved-limited-1795783524，继承270、只续743，合1013且missing排除已答；旧2131200继续SIGSTOP。262旧成功评分复用。

首启Judge2660988因PHOTOBENCH_SPLIT_RESULTS=1拒读独立salvage JSON，0新Judge批次；原错误保留。独立恢复improved-limited-judge-recovery1-20261127/PID2664410，只对该只读评分进程移除split强制环境，兼读旧JSON及分卷manifest，新增8分已实际成功，累计270有效。原QA不重启，Judge2/直连关思考原协议；live_quality_review已接新QA和恢复Judge来源。helper通过Ruff/compile，提交6e5887ba。

全量有效新wake f6c2159a-a25b-4ba3-8b33-7eb3c8aa8c58，本机audit/improved-limited-continue16-monitor仅短状态，监控新QA及独立Judge；旧3ffc观察已因旧Judge失败退出，勿复用旧失败或重放601f。回调核具体阶段只missing、保成功。完整答案轨迹raw留100，其余三组/27补跑保持。

## 2026-11-27 22:55｜磁盘满导致全量保存失败（当前故障）

旧四组wake ec1fb60a回调查实改进大Judge题aac5d481返回answer/question而非score JSON，318成功保留；独立improved-large-judge-recovery1-20261127已prepare逐成功复用，但尚未launch（先缺representative_qa，再scp写失败）。随后查实/home 100%/0可用，改进有限worker.log明确benchmark state persistence failed Errno28。QA2131201/2660987/2234599及原Planner恢复Judge2363673进程已消失，baseline大2131199、27重试2297577和改进有限Judge2664410仍存活；不能称四组正常运行。最后已读改进有限363处理354分；上周大565处理468分；改进大348处理318分，均为故障前/保存快照，尚非最终。

/root所在根分区约15GB空闲，/dev/shm约27GB但需保DB。已向用户异步问是否可将已结束实验完整证据迁/var/tmp校验后保原软链或提供其他存储路径，尚未得到答案，未删除raw/答卷/DB，未迁移。后续先解决容量，核进程/DB真实在途及最后成功保存，补取已完成turn并缺题恢复，禁止按旧列表直接重POST。新大Judge恢复目录representative_qa.py本次scp失败可能含null，必须从已提交源重新传且核SHA后才launch；0新Judge，原318保留。全量监控后续会分别报存储故障，勿重复启动。

## 2026-11-27｜原Planner评分485a回调核对

本机latest最后观察720已处理、恢复Judge进度690有效（原始进程口径，尚未重新合并8题替换统计）；现QA2234599及Judge2363673均无进程。/home仍0可用。judge.log仅留Traceback首行，无完整错误，不能独立断言Judge具体异常。未重启或重答；存储迁移确认仍待，完整结果保留服务器。485a已本机reconciled，之后按实际固定保存点与DB已完成turn核恢复范围。

## 2026-11-27｜改进有限f6c回调核对

最后已保存364已处理/355有效分，比上一快照新增1；QA2660987已退出，独立Judge2664410仍存活，进度355且日志无新增错误。/home持续0可用，不能以评分进程存活判断评分可写入或全量正常；无重启/重答。9条差额须按执行状态逐题确认，不能直接称9题待评分。f6c已reconciled，存储路径确认仍待。

## 2026-11-27｜上周27题磁盘故障恢复2已登记

62dc回调确认为Errno28保存失败，QA2297577退出，原14保存（8completed/6timeout），未进入Judge。现场/home恢复约4.5GB（外部来源未核，不宣称本机释放）。产品8306无pending/running，按原started时间与27清单核DB：另4原turn已failed/failed/complete/partial，9题未派发。60411000 helper先GET投影已有4、独立保存18，score_existing只评有效答卷；原6timeout不重跑。只对剩9建missing9独立QA2/原100600128K，之后Judge2，旧结果不覆盖。

本机Ruff/compile过，recover_account27 SHA35fda9efdca2915d3bca9f5200a3fea2fcf3f5ba13980f2ea6c9dbe22513fd2a、account_retry SHA c2117c5789fba01bb393041579f2941c0893509d0bb850333c66f95e55b5b422远端一致。新控制器wake aab21239-9e1a-4dff-a8c5-ab73988c47f3，目标主聊，服务器baseline-account27-recovery2-20261127。尚未验收prepared/实际launch，不能声称9题已实际运行；回调先查intent/prepared/failure及preserved-scoring/terminal，再给missing9单独注册终态监控。已有intent禁止重放recover脚本；失败只续缺阶段，保护旧27所有结果，完整数据仅100。原四全量磁盘失败另待恢复，未在本轮重启。

## 2026-11-27｜27补跑恢复2已有12答卷评分完成

aab21239控制器成功：18既有结果保留（原14+GET投影4），preserved-scoring完成12有效/0评分失败，QS均值52.7778%、合6.333333分；11JudgeHTTP/12018记录Token，原包唯一校验尚待，6墙钟超时计错。27全题尚未完成，不能提前替换全组汇总。剩9题missing9/PID2983173仍Ssl，home约4.2GB。新只读全程wake265d2c2b-cbe6-4b25-819a-2e1954ebb65f，本机audit/baseline-account27-missing9-monitor，account_retry --remote-root已支持嵌套路径（730d852c Ruff/compile通过）；没有重启QA。完整结果/评分/原包留100。回调先核实际阶段与磁盘，只续missing；完成后统一核27定义SHA、固定来源版本和HTTP，再显式接accepted overrides与live_quality_review。原全量磁盘失败仍另待恢复，不能宣称已全部续跑。

## 2026-11-27｜用户释放空间后四全量已恢复（当前有效）

用户明确要求续跑磁盘故障中断任务；/home核21–22GB可用，准备后18GB。用户此前停掉的上周有限2131198继续T，不恢复。四旧QA均已退出，恢复根full-disk-recovery-20261127：上周大继承584/剩429（GET接18旧turn）、改进大367/646（接16）、改进有限380/633（接16）、原Planner大735/278（接15）；合65既有执行GET投影独立保存，0重答，原来源及评分保留。各快照与已答互斥且各合1013；模型/相册/预算/128K冻结，产品workers均16。

新QA PID3029275/3029276/3029277/3029278，各16；Judge3029280/3029282/3029281/3029279各2直连关思考native_v2。实际均running，改进大已新增1题；评分实际补到488/339/371/706（这是原始评分目录口径，原Planner8替换仍须reviewer合并）。旧等待Judge2131202/2131208/2664410仅SIGSTOP交权，禁止SIGCONT重复评分；旧改进有限2131200继续停。恢复后worker可与已有27补跑共用产品总16workers，未等待无关补跑排空；仅缺题并行，既有turn已先终态GET。

本机3cf6bdab/21e7f128/e45f95d6恢复helper与68f8f27b汇总源更新，Ruff/compile通过，本机提交后同步；初版resume SHA2e6b8843aa298414cfa5264322f8590d85b44de8d48e439a6d0237136d9f349e及continue_four初版SHA b2cc04821a39628168da179911338a9dbe2c80b5afcade1bc261f25a0633b1db已核，后续两小修改已传，最后文件SHA需再落receipt。read_legacy_snapshots仅评分进程兼读JSON/split；authoritative_scores最后覆盖历史旧分，避免已选24重跑分被旧源覆盖。live_quality_review已接恢复根，原Planner8仍显式接版本。

主聊有效wake b97780a4-5453-42fc-8c12-3d57879f54af，本机audit/full-disk-recovery-20261127仅短状态，全部完整文件/原包只100。已有launch禁止重放；失败分QA/Judge/存储只续missing，不放宽JSON。27补跑missing9仍原PID2983173/wake265d继续，不重复。最终需核全1013与定义SHA/答案评分指纹、HTTP/Token/时延和002005指标；65接回结果的具体失败原因待核，不能都称正常成功。

## 2026-11-29｜Flash封存与代码/模型首16复测

用户要求无额度先封存，并用豆包2.1 Lite、Qwen3.7 Plus核上周基线与本周原30c代码；本地119 Strata IQ3_XXS与云Flash同题对比。已完成四组封存清单：100/experiments/flash-sealed-20261129，四QA3029275/76/77/78保持T，各产品16条未收尾记录单列，未重启/取消/重QA或评分。manifest仅记录源SHA与状态文件SHA，原证据原地保留，不复制整库。seal_flash.py SHA41b14986本机/远端一致。

豆包18107真实小请求返回doubao-seed-2-1-lite-260915/48Token；Plus18108初ConnectTimeout、再次实际成功qwen3.7-plus/15Token，不能据第一次断言额度不可用。两入口16K仅旧应用元数据，本次产品上下文统一131072。两代码使用独立8310/8311、各独立冻结SQLite副本/共享媒体，既有向量构本地索引0embedding；100600大预算/关思考/2QA，每种模型两代码并行，先豆包后Plus，每组16后停验收，再扩83。选原83顺序前16，排除用户已指定不重跑的230bf920/8f1df1d0两巨大异常，题单SHA冻结。原Flash旧答案复用，同豆包native_v2 Judge2重评后才比较模型，原Flash分保留；历史约75全量/旧相册不能和诊断16/83直接比。新helper6213486b已本机Ruff/compile及1针对测试通过并push，部署SHA逐文件核对；未修改Agent业务。

100/model-code-retest-20261129/controller.py --launch已确认PID3173787（当前准备阶段，不据此称QA已答）；wake37fb840a-18fb-485a-b57e-51269c784946主聊、状态monitor只回短JSON。已有controller-intent/intent不得重prepare/launch，失败按实际阶段保成功、仅缺项恢复。全部完整答案/轨迹/raw和统计留100。

119通过本机-J100登录asus@192.168.1.119。本地权重/home/asus/ai/strata/models/IQ3_XXS，44G+27G两分片及866M mmproj；Strata0.2.20(build0.1.66)，原serve.log明确stopped，本次新启动预检外层PID963779，目录/home/asus/xy/experiments/strata-retest-20261129。原安装配置131072/kv int8/kv resident20480/auto expertcache，绑定119IP8081、parallel1；119原WeMM等GPU约12GB保持。18138是云Flash转发，不能当本地。wakeaa6f03ae-ccb6-4067-99b6-03165fa940eb独立基础预检，成功后仍须实际图像输入验证，再固定代码/同相册/同16发本地QA。GSQ-RCO处理+IQ3_XXS+Strata的总部署差异不可全归3bit量化。

后续：核准备与旧来源SHA、相册18表、实际模型/工具/视觉；豆包裁判统一复评旧Flash同题，报逐题一致/改善/退化、成本时延及服务异常。模型预算/普通墙钟按错，服务异常与未分null。原27故障补跑仍2服务失败、未发布accepted override，封存不盲试；旧Flash64未收尾不能当已完成。两需求002005未结项。
