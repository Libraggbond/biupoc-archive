---
title: GeoServer /geoserver/topp/wfs 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: geoserver
product: GeoServer
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_rhUam8yRKJbV2QdFMuyqbe0AkJbPXTUs47BW4ws1p9hQCSYzQG0rWoGxYVOuukoO3e1xaTu83K4ER3foPTmlaYgVoPSvQ
references:
- https://github.com/Mr-xn/CVE-2024-36401
- https://cloud.tencent.com/developer/article/2437213
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E5%B1%9E%E6%80%A7%E5%90%8D%E8%A1%A8%E8%BE%BE%E5%BC%8F%E5%89%8D%E5%8F%B0%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-36401).md
- https://blog.csdn.net/bring_coco/article/details/143804097
- https://get-shell.com/4040.html
- https://www.aqtd.com/nd.jsp?id=6894
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://y4tacker.github.io/2024/07/03/year/2024/7/%E6%B5%85%E6%9E%90GeoServer-property-%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2024-36401/
- https://www.secrss.com/articles/67710
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-36401
- https://blog.certcube.com/geoserver-remote-code-execution-cve-2024-36401/
---

# GeoServer /geoserver/topp/wfs 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_rhUam8yRKJbV2QdFMuyqbe0AkJbPXTUs47BW4ws1p9hQCSYzQG0rWoGxYVOuukoO3e1xaTu83K4ER3foPTmlaYgVoPSvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：GeoServer
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

GeoServer是开源地理信息基金会（OSGeo）推出的企业级地理信息系统服务器，是发布、共享和编辑地理空间数据的首选平台。该产品采用Java开发，支持多种地理数据格式（WMS、WFS、WCS等），提供Web地图服务、数据管理和空间分析功能，广泛应用于测绘、国土、交通、环保等国民经济重点行业。GeoServer /geoserver/topp/wfs 接口存在代码执行漏洞，攻击者可通过该接口执行任意Java代码和系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Mr-xn/CVE-2024-36401
- https://cloud.tencent.com/developer/article/2437213
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E5%B1%9E%E6%80%A7%E5%90%8D%E8%A1%A8%E8%BE%BE%E5%BC%8F%E5%89%8D%E5%8F%B0%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-36401).md
- https://blog.csdn.net/bring_coco/article/details/143804097
- https://get-shell.com/4040.html
- https://www.aqtd.com/nd.jsp?id=6894
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://y4tacker.github.io/2024/07/03/year/2024/7/%E6%B5%85%E6%9E%90GeoServer-property-%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2024-36401/
- https://www.secrss.com/articles/67710
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-36401
- https://blog.certcube.com/geoserver-remote-code-execution-cve-2024-36401/
