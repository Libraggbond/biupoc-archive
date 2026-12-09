---
title: 美特CRM getFile存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 美特
product: 美特CRM
published: '2025-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qs8VHH-kxAEA0r_ISrSSOOwgVT2Oqus_uRRbkFuda-xsZz0WplTeJinXuuyVDD0w-qkNnQCzvZ0rdY6dMskdHuukkcqA2UIj0VE
references:
- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12262
- https://cloud.tencent.com/developer/article/2651910
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E
---

# 美特CRM getFile存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qs8VHH-kxAEA0r_ISrSSOOwgVT2Oqus_uRRbkFuda-xsZz0WplTeJinXuuyVDD0w-qkNnQCzvZ0rdY6dMskdHuukkcqA2UIj0VE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：美特CRM
- **收录日期**：2025-06-18
- **PoC 状态**：Not yet public

## 描述

美特CRM 6.5版本 getFile存在任意文件读取漏洞，攻击者可通过构造恶意请求绕过安全限制，直接读取服务器上的敏感文件（如配置文件、数据库凭证、日志文件等），导致系统信息泄露和进一步安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12262
- https://cloud.tencent.com/developer/article/2651910
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E
