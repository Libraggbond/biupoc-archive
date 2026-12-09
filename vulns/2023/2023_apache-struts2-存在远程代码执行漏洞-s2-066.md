---
title: Apache Struts2 存在远程代码执行漏洞(S2-066)
cve: ''
severity: 高危
type: 命令执行
vendor: apache
product: Apache Struts2
published: '2023-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4ggBBY43XQyn7aeC18CrDuArmPU7uFHZK8JMJO6R2iuh92oDxbgneImoh-tDgWnUV4kGLspLm-J_8QOtYTABVM3zSBUOQ-crvb1oJJzG-fw
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=9985
---

# Apache Struts2 存在远程代码执行漏洞(S2-066)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4ggBBY43XQyn7aeC18CrDuArmPU7uFHZK8JMJO6R2iuh92oDxbgneImoh-tDgWnUV4kGLspLm-J_8QOtYTABVM3zSBUOQ-crvb1oJJzG-fw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：Apache Struts2
- **收录日期**：2023-12-12
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）基金会的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。Apache Struts 存在安全漏洞，该漏洞源于file upload参数存在路径遍历漏洞。攻击者可利用该漏洞上传恶意文件并执行远程代码。受影响的产品和版本：Apache Struts 2.0.0至2.5.32版本，6.0.0至6.3.0.1版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=9985
