---
title: 用友 NC /hrss/dorado XML实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ak3iDc2gE6MBg3I-dnGqW6HuEyDn2BJVrY06X_tlott-8Fg1z1ugTghu476e50kCcwG5Xpin9c3zfMqNX85I8ua9nny5KpE
references:
- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- https://cloud.tencent.com/developer/article/2416087
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://cn-sec.com/archives/2375176.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://qkl.seebug.org/vuldb/ssvid-89958
- https://cn-sec.com/archives/2523557.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.cnblogs.com/pa0fu/p/18269330
---

# 用友 NC /hrss/dorado XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ak3iDc2gE6MBg3I-dnGqW6HuEyDn2BJVrY06X_tlott-8Fg1z1ugTghu476e50kCcwG5Xpin9c3zfMqNX85I8ua9nny5KpE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

用友NC系统的hrss/dorado XML实体注入漏洞，可利用xxe漏洞获取服务器敏感数据，可读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- https://cloud.tencent.com/developer/article/2416087
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://cn-sec.com/archives/2375176.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://qkl.seebug.org/vuldb/ssvid-89958
- https://cn-sec.com/archives/2523557.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.cnblogs.com/pa0fu/p/18269330
