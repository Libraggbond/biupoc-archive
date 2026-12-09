---
title: 用友NC importCombo XML实体注入（XXE）漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 用友
product: 用友NC
published: '2025-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dBtc6flKTratRJ344Zyef6z-OYRstXR_jQ77SSg0Z5tTOF2BGqaac4ywG4KhQ6IBvB8c5T20F61M-gl8SnRbv-VBZamWKN37Te2wXukl
references:
- https://mrxn.net/jswz/yonyou-nc-portalcombo-importCombo-xxe.html
- https://cn-sec.com/archives/4983739.html
- https://www.gm7.org/archives/38995
- https://www.ddpoc.com/DVB-2025-9897.html
- https://security.zone.ci/secarticles/wx/494031.html
- http://cn-sec.com/archives/4357266.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://mdr.skyeye.qianxin.com/forum/article/787
---

# 用友NC importCombo XML实体注入（XXE）漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dBtc6flKTratRJ344Zyef6z-OYRstXR_jQ77SSg0Z5tTOF2BGqaac4ywG4KhQ6IBvB8c5T20F61M-gl8SnRbv-VBZamWKN37Te2wXukl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：用友NC
- **收录日期**：2025-08-12
- **PoC 状态**：Not yet public

## 描述

用友NC系统存在XML外部实体注入（XXE）漏洞。攻击者可通过构造恶意XML文件，利用importCombo接口上传并解析，实现任意文件读取或SSRF攻击等攻击

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-portalcombo-importCombo-xxe.html
- https://cn-sec.com/archives/4983739.html
- https://www.gm7.org/archives/38995
- https://www.ddpoc.com/DVB-2025-9897.html
- https://security.zone.ci/secarticles/wx/494031.html
- http://cn-sec.com/archives/4357266.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://mdr.skyeye.qianxin.com/forum/article/787
