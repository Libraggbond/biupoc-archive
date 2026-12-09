---
title: Apache Kylin getSparkSubmitCmd命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: apache
product: Apache Kylin
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OYOyMfYSqivytzLlQfVncamxC3nq96N4IEBZXKnDNy31gMt9Vbzg95QbQ2SPgeUho_O8_IrUARSj3oA33RgrtrqN3vrXvgRX6sh-
references: []
---

# Apache Kylin getSparkSubmitCmd命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OYOyMfYSqivytzLlQfVncamxC3nq96N4IEBZXKnDNy31gMt9Vbzg95QbQ2SPgeUho_O8_IrUARSj3oA33RgrtrqN3vrXvgRX6sh-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Apache Kylin
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Apache Kylin存在命令注入漏洞。该漏洞是由于Apache Kylin允许攻击者在构建数据集时设置不安全的"kylin.engine.spark-cmd"配置项导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
