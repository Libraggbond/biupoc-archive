---
title: 云之家智能协同云OA XML实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: ''
product: 云之家
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R_Crf4dhNgIDApD4bpYrjrfjxRsFcwzK0774fSj9z1jVESQFhrscfD_RlTXi7BEDC_Z_db8B2xYKim4f6EPSIzZ6bY38ro9YR9oI
references:
- https://www.secevery.com/toBugInfo?id=1871449452026052610
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://github.com/ahisec/nuclei-tps/
- https://www.saury.net/poc-navigation
- https://peiqi.wgpsec.org/dynamic/
- https://www.cnblogs.com/3cH0-Nu1L/p/18221309
---

# 云之家智能协同云OA XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R_Crf4dhNgIDApD4bpYrjrfjxRsFcwzK0774fSj9z1jVESQFhrscfD_RlTXi7BEDC_Z_db8B2xYKim4f6EPSIzZ6bY38ro9YR9oI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：云之家
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1871449452026052610
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://github.com/ahisec/nuclei-tps/
- https://www.saury.net/poc-navigation
- https://peiqi.wgpsec.org/dynamic/
- https://www.cnblogs.com/3cH0-Nu1L/p/18221309
