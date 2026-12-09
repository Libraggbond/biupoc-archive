---
title: GeoServer /topp/wfs 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: geoserver
product: GeoServer
published: '2024-12-25 11:32:24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LSsgB7TN3HB2lW27g8Fcfr69sGn1DMHgN-3Tta-QCsrDuUIVMMjKXBIFir9-ktV6uR5McER_vXLqeAFAxTVEGAbJ7Uuxb0o
references:
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://cloud.tencent.com/developer/article/2437213
- https://www.cnblogs.com/x3cc/p/19081102
- https://get-shell.com/4040.html
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://blog.csdn.net/bring_coco/article/details/143804097
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://cn-sec.com/archives/2937453.html
- https://xsx.tw/hack/3702/
- https://cloud.tencent.com/developer/article/2435923
- https://github.com/Mr-xn/CVE-2024-36401
- https://github.com/vulhub/vulhub/blob/master/geoserver/CVE-2024-36401/README.md
- https://nvd.nist.gov/vuln/detail/CVE-2024-36401
- https://www.secrss.com/articles/67710
- https://rivers.chaitin.cn/blog/cq940v90lnechd242lhg
---

# GeoServer /topp/wfs 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LSsgB7TN3HB2lW27g8Fcfr69sGn1DMHgN-3Tta-QCsrDuUIVMMjKXBIFir9-ktV6uR5McER_vXLqeAFAxTVEGAbJ7Uuxb0o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：GeoServer
- **收录日期**：2024-12-25 11:32:24
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://cloud.tencent.com/developer/article/2437213
- https://www.cnblogs.com/x3cc/p/19081102
- https://get-shell.com/4040.html
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://blog.csdn.net/bring_coco/article/details/143804097
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://cn-sec.com/archives/2937453.html
- https://xsx.tw/hack/3702/
- https://cloud.tencent.com/developer/article/2435923
- https://github.com/Mr-xn/CVE-2024-36401
- https://github.com/vulhub/vulhub/blob/master/geoserver/CVE-2024-36401/README.md
- https://nvd.nist.gov/vuln/detail/CVE-2024-36401
- https://www.secrss.com/articles/67710
- https://rivers.chaitin.cn/blog/cq940v90lnechd242lhg
