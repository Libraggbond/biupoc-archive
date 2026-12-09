---
title: 网神 SecGate 3600 防火墙 /?g=route_ispinfo_import_save 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 网神SecGate 3600
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o1CCt4gLNKlOu4pqXJmaEOSV7TeHSBne4WNvK35fy1dzNeJDS9SkBM3iMyhsE-7NI8Stad3Q07YcvGoC73oxKM0aeBqy5QhvXocm7bepWvUVIMHdsu1eeSR9yh4X34LpvlN1MOZyAjhK
references:
- https://cn-sec.com/archives/3536400.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://github.com/zan8in/pocwiki/blob/main/%E7%BD%91%E7%A5%9E%E9%98%B2%E7%81%AB%E5%A2%99_app_av_import_save%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5835.html
- https://peiqi.wgpsec.org/wiki/iot/%E5%A5%87%E5%AE%89%E4%BF%A1/%E7%BD%91%E7%A5%9E%20SecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99%20obj_app_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/weixin_43567873/article/details/137401010
- https://www.cnblogs.com/pursue-security/p/17664417.html
---

# 网神 SecGate 3600 防火墙 /?g=route_ispinfo_import_save 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o1CCt4gLNKlOu4pqXJmaEOSV7TeHSBne4WNvK35fy1dzNeJDS9SkBM3iMyhsE-7NI8Stad3Q07YcvGoC73oxKM0aeBqy5QhvXocm7bepWvUVIMHdsu1eeSR9yh4X34LpvlN1MOZyAjhK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：网神SecGate 3600
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

网神 SecGate 3600 防火墙存在文件上传漏洞，攻击者可以通过上传恶意文件获取服务器控制权限，可能导致敏感信息泄露、数据篡改以及服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3536400.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://github.com/zan8in/pocwiki/blob/main/%E7%BD%91%E7%A5%9E%E9%98%B2%E7%81%AB%E5%A2%99_app_av_import_save%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5835.html
- https://peiqi.wgpsec.org/wiki/iot/%E5%A5%87%E5%AE%89%E4%BF%A1/%E7%BD%91%E7%A5%9E%20SecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99%20obj_app_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/weixin_43567873/article/details/137401010
- https://www.cnblogs.com/pursue-security/p/17664417.html
