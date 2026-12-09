---
title: Apache Tika 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: apache
product: Apache Tika
published: '2016-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qAK0mqB9vdRaFoMLLLW7fJnhckTXo7QxhgAOIrEDpFcXCoz2Q5OkAmc-ANe3Tn75ifSnw12DbXda
references: []
---

# Apache Tika 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qAK0mqB9vdRaFoMLLLW7fJnhckTXo7QxhgAOIrEDpFcXCoz2Q5OkAmc-ANe3Tn75ifSnw12DbXda) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Apache Tika
- **收录日期**：2016-12-16
- **PoC 状态**：Not yet public

## 描述

Apache Tika是美国阿帕奇（Apache）软件基金会的一个集成了POI（使用Java程序对Microsoft Office格式文档提供读和写功能的开源函数库）、Pdfbox（读取和创建PDF文档的纯Java类库）并为文本抽取工作提供了统一界面的内容抽取工具集合。 Apache Tika 1.9版本中的Apache Tika server存在信息泄露漏洞。攻击者可借助HTTP fileUrl头利用该漏洞读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
