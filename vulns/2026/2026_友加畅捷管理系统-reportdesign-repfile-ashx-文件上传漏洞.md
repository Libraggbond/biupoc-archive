---
title: 友加畅捷管理系统 /ReportDesign/RepFile.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/68xqA_0Pzn0WovN_Yqbkb1Sec-gUOcQFONs414RDBQ-5jQbcQzIvwaEwIqIa4sAcgk241OjPppDVAo2k1REcbwoM-R-A7J1vqIVsdkhwG1yIBal4uwf7VjfgsJ84EfARzg
references:
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://mrxn.net/jswz/page/8
- https://cn-sec.com/archives/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/8
- https://www.ddpoc.com/DVB-2025-10444.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
---

# 友加畅捷管理系统 /ReportDesign/RepFile.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/68xqA_0Pzn0WovN_Yqbkb1Sec-gUOcQFONs414RDBQ-5jQbcQzIvwaEwIqIa4sAcgk241OjPppDVAo2k1REcbwoM-R-A7J1vqIVsdkhwG1yIBal4uwf7VjfgsJ84EfARzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：友加畅捷管理系统
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统是企业级综合管理平台，提供财务管理、人力资源管理、客户关系管理等功能模块，广泛应用于制造业、零售业等行业。该系统的 ReportDesign/RepFile.ashx 接口存在任意文件上传漏洞。攻击者可通过 RepFile 参数指定文件路径，Type=SaveRepFileData 触发文件上传功能，由于未对文件类型和路径进行有效验证，攻击者可上传恶意 ASPX 文件到服务器可执行目录，造成远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://mrxn.net/jswz/page/8
- https://cn-sec.com/archives/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/8
- https://www.ddpoc.com/DVB-2025-10444.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
