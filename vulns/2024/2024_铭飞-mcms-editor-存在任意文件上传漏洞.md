---
title: 铭飞 MCMS editor 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: mingsoft
product: MCMS
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9h8lmvczTUCc5NhnG2jtBIvs3SBY_MEy3LqnpV6NKy5OnCmSOMczi51UvffwKJo51gI78DkrRCBd8NOFc1xtnT9S_9FAPBEdco6VyQ
references: []
---

# 铭飞 MCMS editor 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9h8lmvczTUCc5NhnG2jtBIvs3SBY_MEy3LqnpV6NKy5OnCmSOMczi51UvffwKJo51gI78DkrRCBd8NOFc1xtnT9S_9FAPBEdco6VyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：MCMS
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

MingSoft MCMS是中国铭飞（MingSoft）公司的一个完整开源的 J2ee 系统。Mingsoft MCMSUeditor组件任意文件上传漏洞，该漏洞源于该接口能够构造任意后缀名并且通过{../}绕过目录穿越限制从而实现任意文件上传，攻击者能够利用该漏洞上传jsp文件或者htm模版文件来实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
