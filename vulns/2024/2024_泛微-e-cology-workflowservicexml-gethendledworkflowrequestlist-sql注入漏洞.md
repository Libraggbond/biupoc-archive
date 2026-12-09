---
title: 泛微 E-cology WorkflowServiceXml getHendledWorkflowRequestList SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微E-cology
published: '2024-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D9DOW8vA_4Tprkg5fkSgcrPHdkkHodIp_MrLJGgRB8awR5sfGxk7pAqrAWXMn2dndzTUgGuVgn6sg9pZZ9xVvbKXumjvwClqqbR32JH6eeicZ4SMysv0oVdVnQnMT54a6Je0dA
references:
- https://stack.chaitin.com/vuldb/detail/ee958c22-c331-443e-bcda-3759dc369f8b
---

# 泛微 E-cology WorkflowServiceXml getHendledWorkflowRequestList SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D9DOW8vA_4Tprkg5fkSgcrPHdkkHodIp_MrLJGgRB8awR5sfGxk7pAqrAWXMn2dndzTUgGuVgn6sg9pZZ9xVvbKXumjvwClqqbR32JH6eeicZ4SMysv0oVdVnQnMT54a6Je0dA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-cology
- **收录日期**：2024-04-16
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是一款由泛微网络科技开发的协同管理平台，支持人力资源、财务、行政等多功能管理和移动办公。2024年7月，泛微官方发布了新补丁，修复了一处SQL注入漏洞。经分析，攻击者无需认证即可利用该漏洞，建议受影响的客户尽快修复漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ee958c22-c331-443e-bcda-3759dc369f8b
