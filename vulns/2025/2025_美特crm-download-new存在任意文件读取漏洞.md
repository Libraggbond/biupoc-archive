---
title: 美特CRM download-new存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 美特
product: 美特CRM
published: '2025-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SWxOYMZ4bNxLk4dW9BOf5JVBF4NA1KZrRrCqVGXFgamYqGP2kON4rLSKJjYPDZKj0iFAPJuBmB24eA_mPxwwb-KumUGTV1PKh26JYdxlZg
references:
- https://www.ihonker.com/thread-33380-1-1.html
- https://mrxn.net/jswz/metasoft-download-new-fileread.html
- https://cn-sec.com/archives/4437421.html
- https://www.wlaqsys.com/archives/12289
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 美特CRM download-new存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SWxOYMZ4bNxLk4dW9BOf5JVBF4NA1KZrRrCqVGXFgamYqGP2kON4rLSKJjYPDZKj0iFAPJuBmB24eA_mPxwwb-KumUGTV1PKh26JYdxlZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：美特CRM
- **收录日期**：2025-07-16
- **PoC 状态**：Not yet public

## 描述

美特CRM系统download-new.jsp存在任意文件读取漏洞，攻击者可通过构造恶意请求绕过安全限制，直接读取服务器上的敏感文件（如配置文件、数据库凭证、日志文件等），导致系统信息泄露和进一步安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ihonker.com/thread-33380-1-1.html
- https://mrxn.net/jswz/metasoft-download-new-fileread.html
- https://cn-sec.com/archives/4437421.html
- https://www.wlaqsys.com/archives/12289
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
