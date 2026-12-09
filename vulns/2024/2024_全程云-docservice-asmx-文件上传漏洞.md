---
title: 全程云 /DocService.asmx 文件上传漏洞
cve: ''
severity: 中危
type: 文件上传
vendor: ''
product: 全程云
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wiNdmC1S2rAJoSyTy_NK0h2GZfCEIJUOfzRN1H32aANayngAk3_0_CmWzrex953A5nL9mga0XyYUv1ZFvVe8Ircfx2R9d1kZ
references:
- https://blog.csdn.net/m0_73334898/article/details/142859388
- https://cn-sec.com/archives/3106730.html
- https://github.com/zan8in/wy876-POC
- http://download.csdn.net/blog/column/10118303/141362242
---

# 全程云 /DocService.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wiNdmC1S2rAJoSyTy_NK0h2GZfCEIJUOfzRN1H32aANayngAk3_0_CmWzrex953A5nL9mga0XyYUv1ZFvVe8Ircfx2R9d1kZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件上传
- **影响产品**：全程云
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

全程云OA为企业提供日常办公管理、公文管理、工作请示、汇报、档案、知识体系、预算控制等26个功能，超过100多个子模块。为企业内部提供高效、畅通的信息渠道，同时也能大力推动公司信息系统发展，提高企业的办公自动化程度和综合管理水平，加快企业信息的流通，提高企业市场竞争能力。全程云OA /DocService.asmx 接口存在任意文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个&nbsp;web&nbsp;服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/m0_73334898/article/details/142859388
- https://cn-sec.com/archives/3106730.html
- https://github.com/zan8in/wy876-POC
- http://download.csdn.net/blog/column/10118303/141362242
