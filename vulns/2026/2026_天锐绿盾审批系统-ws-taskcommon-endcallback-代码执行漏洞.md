---
title: 天锐绿盾审批系统 /ws/taskCommon/endCallback 代码执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SmhYpVM75jYPg5YQ-uD15ckuMf4cdLCqSlt5zS7_qv1MX2vil5Qnew-YDnbtiuW5WpTigqs1S-GGMcSppqHaqfT0TUI9nZFyi6ViPMjQCJW56VUyWKQCQSASJpOBc_jgXQ
references:
- https://mrxn.net/jswz/trwfe-endCallback-rce.html
---

# 天锐绿盾审批系统 /ws/taskCommon/endCallback 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SmhYpVM75jYPg5YQ-uD15ckuMf4cdLCqSlt5zS7_qv1MX2vil5Qnew-YDnbtiuW5WpTigqs1S-GGMcSppqHaqfT0TUI9nZFyi6ViPMjQCJW56VUyWKQCQSASJpOBc_jgXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-01-16
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统（TIPPAY）的 /ws/taskCommon/endCallback 接口存在 Fastjson 反序列化漏洞。该漏洞影响 Fastjson 1.2.7 版本，请求体中 data 数组内的 JSON 对象被直接用于 JSONObject.parseObject 进行反序列化操作，未对用户输入进行安全过滤。攻击者可以通过构造恶意的 JSON 数据（使用 JdbcRowSetImpl 类）触发 JNDI 注入，从而执行任意命令或代码。使用 Java Chains 的 JNDILDAPDeserializePayload 下的 Fastjson 反序列化链配合 One For All Echo 回显来完成利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-endCallback-rce.html
