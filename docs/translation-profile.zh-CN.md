# Emil Kowalski Skills 中文化档案

同步上游后先读本档案，再处理新增或变更内容。

## 项目定位

- 上游项目：`emilkowalski/skills`
- 中文 fork：`oldwinter/emilkowalski-skills`
- 当前同步上游 commit：`8191efe18fc813cc77854c0b7dc10960d18130fa`
- 主要安装面：skills CLI、Claude Code 插件、直接读取 `skills/`
- 中文 runtime 入口：22 个 `skills/*/SKILL.md`

## 中文化目标

保留 Emil 的动画与界面设计原则、示例术语、代码和精确数值；每个 skill 入口在 frontmatter 后增加中文执行导读。产品名、库名、动画术语、URL、命令、JSON 键、schema 和 skill slug 不翻译。

## 安装与交付

```bash
npx skills add oldwinter/emilkowalski-skills --full-depth
```

```text
/plugin marketplace add oldwinter/emilkowalski-skills
/plugin install emil@emilkowalski
```

安装后 runtime 直接读取中文 fork 的 `skills/*/SKILL.md`。插件 metadata 的 `repository` 指向 `oldwinter/emilkowalski-skills`；作者、主页和上游参考链接保留。

## 翻译边界

- 翻译：README 中文安装块、中文执行导读、性能速查的中文说明。
- 不翻译：技能执行正文、命令、API、默认值、测试断言、golden 字符串、路径和 URL。
- 已知例外：`emil-design-eng` 的组件与 clip-path 实现段落放在 `COMPONENTS.md`，入口保留链接；这是为了维持渐进加载，不改变规则。
- 已知例外：`fix-layout-shift` 的测量命令、选择器和报告字段保持英文。
- 已知例外：Swift 工具链基线跟随上游，当前为 Swift 6.3，6.4 功能仍按上游标记为未发布。

## 同步后检查

- `git diff --check`
- 冲突标记扫描必须无输出
- `python3 -m unittest discover -s test -p 'test_*.py' -v`
- 22 个 `skills/*/SKILL.md` 均包含中文导读并保留原 frontmatter `name`
