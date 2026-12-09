---
title: 用友政务财务系统 /billdesigner/office/downloadTemplate 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: microsoft
product: 用友政务财务系统
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fDNdMmvpqgfIjvvLLlz1GeEV88TQYjyjWPKxZRqcYa7TDAfZ_HiMrfpoO8nPdUpa7o5si2C77i-vNtw5Sw2oD91jUby2G6vkuhAmrkVzhU7Tz8jry5YUrp8vr4Gbe7gKraxeVaEkdEsMuNBA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-19406
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%94%BF%E5%8A%A1%E8%B4%A2%E5%8A%A1%E7%B3%BB%E7%BB%9FFileDownload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3023334.html
---

# 用友政务财务系统 /billdesigner/office/downloadTemplate 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fDNdMmvpqgfIjvvLLlz1GeEV88TQYjyjWPKxZRqcYa7TDAfZ_HiMrfpoO8nPdUpa7o5si2C77i-vNtw5Sw2oD91jUby2G6vkuhAmrkVzhU7Tz8jry5YUrp8vr4Gbe7gKraxeVaEkdEsMuNBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：用友政务财务系统
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

用友项目管理系统是用友网络科技股份有限公司面向政府和企业用户推出的项目管理解决方案，是财务云产品的重要组成部分。该产品提供项目立项、预算管理、合同管理、资金管理、绩效评价等全生命周期管理功能，支持多区划、多年度的复杂业务场景，广泛应用于政府财政、财务核算等国民经济重点领域。用友项目管理系统的 /billdesigner/office/downloadTemplate 接口存在文件读取漏洞，攻击者可以通过构造恶意的 fileName 参数，使用路径穿越序列 ../ 读取服务器上的任意文件，包括敏感配置文件、密钥文件等，导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-19406
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%94%BF%E5%8A%A1%E8%B4%A2%E5%8A%A1%E7%B3%BB%E7%BB%9FFileDownload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3023334.html
