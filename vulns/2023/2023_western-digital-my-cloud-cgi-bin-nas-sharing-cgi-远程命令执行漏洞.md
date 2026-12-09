---
title: Western Digital My Cloud /cgi-bin/nas_sharing.cgi 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Western Digital My Cloud
published: '2023-08-19 23:15:55'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bfzFGQNkxVW1iSUVCyjCDXMq7IkhXmCVVQYj9jFIDpAicnTOu26Xzh-GYg3nBEQU6a9_0TPWy02rgf-ee72zvUx030uLMwEqp3vjl83dGs0ALUuIzbNnnxQ-b_GW73xaHr7G
references:
- https://stack.chaitin.com/vuldb/detail/c8175b96-7cc5-44db-ab09-4d9d8a4f338c
---

# Western Digital My Cloud /cgi-bin/nas_sharing.cgi 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bfzFGQNkxVW1iSUVCyjCDXMq7IkhXmCVVQYj9jFIDpAicnTOu26Xzh-GYg3nBEQU6a9_0TPWy02rgf-ee72zvUx030uLMwEqp3vjl83dGs0ALUuIzbNnnxQ-b_GW73xaHr7G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Western Digital My Cloud
- **收录日期**：2023-08-19 23:15:55
- **PoC 状态**：Not yet public

## 描述

Western Digital My Cloud的/cgi-bin/nas_sharing.cgi存在硬编码，攻击者可利用该漏洞执行任意命令。影响产品： MyCloud <= 2.30.165，MyCloudMirror <= 2.30.165，My Cloud Gen 2， My Cloud PR2100，My Cloud PR4100，My Cloud EX2 Ultra，My Cloud EX2，My Cloud EX4， My Cloud EX2100，My Cloud EX4100，My Cloud DL2100，My Cloud DL4100

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c8175b96-7cc5-44db-ab09-4d9d8a4f338c
