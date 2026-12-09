---
title: 内训宝scorm存在任意文件上传漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 内训宝scorm
published: '2025-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cSUC3PKTpVSB1zbJ5Dxg_65zAg60LWyi7DpQ6M0n9_xGJTgOYPVgcRPE2fJ1ay7PcbhPje-__KQ-owl-H_RPwkVrIwyPoCY
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8959.html
- https://cn-sec.com/archives/3752094.html
- https://cn-sec.com/archives/3604249.html
- https://blog.csdn.net/jd_cx/article/details/148267483
- https://github.com/hackoadmin/POC2
- https://cn-sec.com/archives/tag/%E5%86%85%E8%AE%AD%E5%AE%9D
---

# 内训宝scorm存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cSUC3PKTpVSB1zbJ5Dxg_65zAg60LWyi7DpQ6M0n9_xGJTgOYPVgcRPE2fJ1ay7PcbhPje-__KQ-owl-H_RPwkVrIwyPoCY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：内训宝scorm
- **收录日期**：2025-03-13
- **PoC 状态**：Not yet public

## 描述

内训宝为北京内训宝科技有限公司专门用于培训行业所开发的一款基于java的服务平台。 内训宝企业培训平台 upload/scorm接口存在文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8959.html
- https://cn-sec.com/archives/3752094.html
- https://cn-sec.com/archives/3604249.html
- https://blog.csdn.net/jd_cx/article/details/148267483
- https://github.com/hackoadmin/POC2
- https://cn-sec.com/archives/tag/%E5%86%85%E8%AE%AD%E5%AE%9D
