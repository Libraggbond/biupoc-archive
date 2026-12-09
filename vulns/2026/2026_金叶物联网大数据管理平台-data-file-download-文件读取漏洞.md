---
title: 金叶物联网大数据管理平台 /data/file/download 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 金叶物联网大数据管理平台
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0m2tlBUkSRypvkmcOclovfZYe2RDbONf-y5mMJIncLRH_EDEA3ZGDLYFP-0QcYfeevaCBLXNDKrujKdTyFFNTETu8ld8-2SYtcM9QZzXNo957WFBT3tT4OmmOm635uVaoZD84rzL
references:
- https://zone.ci/secarticles/wx/540030.html
- https://cn-sec.com/archives/5263780.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8F%B6%E7%89%A9%E8%81%94%E7%BD%91
- https://zone.ci/e/search/result/index.php?page=3&searchid=720
---

# 金叶物联网大数据管理平台 /data/file/download 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0m2tlBUkSRypvkmcOclovfZYe2RDbONf-y5mMJIncLRH_EDEA3ZGDLYFP-0QcYfeevaCBLXNDKrujKdTyFFNTETu8ld8-2SYtcM9QZzXNo957WFBT3tT4OmmOm635uVaoZD84rzL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：金叶物联网大数据管理平台
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

金叶物联网大数据管理平台是一个专业的物联网设备管理和大数据分析平台，为企业提供物联网设备接入、数据采集、数据分析等核心功能，广泛应用于智能制造、能源管理、环境监测等物联网应用场景。该平台 /data/file/download 接口存在文件读取漏洞，攻击者可通过目录穿越读取服务器任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/secarticles/wx/540030.html
- https://cn-sec.com/archives/5263780.html
- https://cn-sec.com/archives/tag/%E9%87%91%E5%8F%B6%E7%89%A9%E8%81%94%E7%BD%91
- https://zone.ci/e/search/result/index.php?page=3&searchid=720
