# ORA 与 RUA 文章

文章为中文研究博客，位置 `public/blog/2026-12-ora-rua/`。使用白底、Hanken Grotesk 与中文无衬线字体、蓝色强调、桌面左侧目录。字体附 SIL OFL 许可证。页面不显示版本编号或比较入口。旧预览链接跳转到这一篇文章。

用户希望从两种范式都有潜力这一出发点，分析设计差异及其原因，再探索统一或择优组合。开头用表格比较工具、动作粒度、动作编码与训练经验。正文按工具、动作接口、动作表示、数据来源四个topic展开，每节小结。四阶段数据提案收在第四节。

提案先组合工具辅助推理与压缩连续动作，再研究多本体预训练到专用 FSQ 的适配，以及 demo 与交互经验的结合。当前提案倾向以连续chunk统一输出，Waypoint的适用范围仍按底层反馈能力判断。拟议的收益和适配成本均待实验验证。

## 证据与范围

文献中的成功率保留各自评价协议。ORA 一个 chunk 为五步、每步20维，共100个标量。167 ms 是执行时长，不等同于完整反馈修正延迟。Fast-RUA 使用 held-out RoboLab 结果，不将 LIBERO 训练曲线当作部署准确率。PEAR、Fast-RUA 与 HITCH 的接口各不相同。

三张正文图表由 matplotlib 生成，数据为 `evidence.json`。`scripts/blog/ora_rua_article_figures.py` 重建当前图表，`ora_rua_figures.py` 提供共享绘图与合成文本 token 测量函数。

文本 token 测量使用100个合成5×20数组，紧凑格式、固定两位小数，Qwen3.5-9B tokenizer 均值501.48，范围501–502。不是机器人 rollout，也没有匹配FSQ重建精度。

PEAR原始日志来自独立任务 `/home/elijah/Documents/projects/papers/artifacts/pear-cot-20261218/`。正式公开权重 revision `65176e435e5fa80a059ebfafaf8215e6ad00a83e`。正文引用空间方向、模型假设的像素尺度、位移换算与新观测修正。原图512×512，模型自行假设480×480、90°FOV与相机距离，不能当作测得深度或相机标定。

证据页 `pear-evidence/` 提供原文行号、完整prompts、token IDs、两视角RGB、动作、原生控制与feedback、transcripts、manifest与ZIP。`scripts/blog/ora_rua_cot_evidence.py` 从原始文件复制并逐份验证SHA256。模型只接收state与RGB历史，reward/outcome/native actions仅供审计。

task0为9轮、113原生步、9507生成tokens、8983 thinking tokens。task1为8轮、121原生步、7366生成tokens、6893 thinking tokens。thinking计数为结束标记前的token IDs，不是空间推理占比。两项均满足LIBERO自动放置判据，没有预算截断。末次夹爪命令保持，没有额外松爪、终止后RGB或模型自主确认。这些个例不估计整体准确率。

上游vLLM将视觉FP32权重转为BF16，与官方优化引擎有精度与内核差异，不能声称逐token复现论文引擎或论文成功率。采集完成、summary写入和验证后出现launcher尾部报错。原始日志保留，复现入口改为launcher快照，语法检查通过，没有新增推理验证该收尾修复。两项采集的GPU占用已释放。

## 本地预览与验证

运行 `npm run build` 后，用 `python3 -m http.server 5188 --bind 0.0.0.0 --directory dist` 预览。访问 `http://localhost:5188/blog/2026-12-ora-rua/`。

页面包含 noindex，未加入主页索引，未发布或推送。前期排版与证据的本地备份位于 `/home/elijah/Documents/projects/papers/artifacts/blog-layout-archive/`，不进入网站构建。

构建、桌面与手机排版、目录跳转、内部锚点、折叠详情与回顶检查通过。原始证据文件hash、ZIP完整性及本地链接验证通过。历史检查截图与报告在 `/tmp/ora-blog-v2-qa/`。

统一文章入口后，1440/1024/390/320px检查通过，设计对照与提案目录激活、锚点正常。236份证据文件hash与ZIP和链接再次通过检查。旧预览入口均跳转到统一文章，正文不含版本标识或比较按钮。

## Spatial全任务采集

已新增pear-evidence/spatial/，覆盖全部10任务trial0、87轮，8项满足LIBERO自动判据，task4/8单轮8192token上限截断，未过滤。正文保持精简，扩展结果放在折叠说明与独立证据页。原始PNG、生成和prompt token IDs、所有CoT、动作与feedback完整保留。前两项逐项生成，后八项批处理，精度与预算区别明确保留。

视频是20Hz native-action重放，省略推理等待，逐轮state一致但RGB重渲染有像素差异，末帧不等同模型输入。独立页提供10段视频、72.75秒合辑、原始数据及视频ZIP。打包脚本ora_rua_spatial_collection.py逐文件核对hash。

扩展证据页1137份源文件hash通过，全部87轮保留，两个ZIP完整性通过，10段视频与合辑元数据可加载，合辑72.75秒。1440/390/320px无整页横向溢出，Task4/8明确显示为截断。页面链接与构建检查通过。

## 按主讨论最新反馈压缩结构

已读取指定会话88dd3578-2f5a-4341-9ecf-5c4375866821的全部84条可见活动，并核对原始jsonl末尾用户消息与批注。依据用户反馈把七个展开章节收成四个topic。Perception突出主动读取depth等传感量，不只围绕遮挡搜索。Computation独立说明已有信息上的计算卸载。仅在动作接口到动作表示之间保留连续chunk编码成本的因果过渡，数据来源以独立观察提出。

第四节收拢用户认可的四阶段管线，多源异构预训练、目标本体生成数据并切FSQ、真机适配、交互RL。不采用主讨论中未经验证的数据占比、百条真机足够、模型已获得固定收益等结论。保留仿真teacher可快闭环、可记录底层连续动作的关键判断，不将慢速高层决策误当成仿真数据能力上限。

默认可读正文约1524个汉字（不含折叠证据与参考文献），改前约3987字，减少约62%。CoT长片段、ORA分项图、HITCH执行消融、训练收益图移入对应折叠证据，动作token图保留正文。原始证据与全部视频文件未改，1390份文件hash比对。修改前文章已本地归档。


## 2026-12-19 结尾与研究问题修订

已通过 Paseo 只读查看主讨论 `88dd3578-2f5a-4341-9ecf-5c4375866821`，将结尾改为从第一性原理推导的设计取舍，以及仍需实验回答的三个问题。信息获取、可编程计算、动作编码开销解释组合工具与压缩连续动作的选择，不据此宣称已验证成功率或训练数据效率。

后续研究集中在人类 demo 的 hindsight tool-use relabeling 是否有效，浮点数多本体预训练是否改善泛化并降低 FSQ SFT 数据需求，以及时间相关高斯轨迹扰动推前到 FSQ 软标签是否优于 one-hot。前文同步明确能重建查询不等于能学会调用，调用目标与时机也必须由当时可得观测支持。高斯扰动经过非线性 encoder 后不保证高斯分布，未采用主讨论中精确闭式积分或少样本收益已成立的表述。

这次只改本地 draft 文字，不提交或推送。线上仍是此前的轻量正文与图表版本，原始记录留在 papers/artifacts，不要按历史证据打包说明自动恢复到网站发布目录。
