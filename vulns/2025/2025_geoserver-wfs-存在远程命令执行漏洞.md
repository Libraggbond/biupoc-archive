---
title: geoserver wfs 存在远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: geoserver
product: GeoServer
published: '2025-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PYnpQEW0rRec2ujfU2TLlkfNhECayk88OPBrdcHTxvQVLEX62ZIOA5xcvqIw1ZS6WiVIsCK-sDglsWkXX628_3gev_7ofEg
references:
- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://cloud.tencent.com/developer/article/2437213
- https://www.cnblogs.com/LeouMaster/p/18212929
- https://ddpoc.com/DVB-2025-8848.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/141123460
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E7%B3%BB%E7%BB%9Fwms%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://get-shell.com/4040.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202407/t20240704_103927.html
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://www.cnblogs.com/x3cc/p/19081102
- https://cloud.tencent.com/developer/article/2435923
- https://www.seczone.cn/news/453.html
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://cn-sec.com/archives/2937453.html
- https://www.sohu.com/a/791580568_786896
- https://blog.certcube.com/geoserver-remote-code-execution-cve-2024-36401/
- https://www.hnitns.com/index.php?id=258
- https://blog.csdn.net/bring_coco/article/details/143804097
- https://xsx.tw/hack/3702/
- https://blog.51cto.com/u_15891519/11384413
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://github.com/Mr-xn/CVE-2024-36401
- https://www.sonicwall.com/blog/geoserver-rce-vulnerability-cve-2024-36401-being-exploited-in-the-wild
- https://www.keysight.com/blogs/en/tech/nwvs/2024/09/03/cve-2024-36401-rce-in-geoserver
- https://nvd.nist.gov/vuln/detail/cve-2024-36401
---

# geoserver wfs 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PYnpQEW0rRec2ujfU2TLlkfNhECayk88OPBrdcHTxvQVLEX62ZIOA5xcvqIw1ZS6WiVIsCK-sDglsWkXX628_3gev_7ofEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：GeoServer
- **收录日期**：2025-02-24
- **PoC 状态**：Not yet public

## 描述

GeoServer 是基于 Java 的软件服务器，允许用户查看和编辑地理空间数据。使用开放地理空间联盟（OGC）提出的开放标准，GeoServer在地图创建和数据共享方面具有极大的灵活性。geoserver wfs 存在远程命令执行漏洞，攻击者可利用该漏洞获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/amoy6228/CVE-2024-36401_Geoserver_RCE_POC
- https://cloud.tencent.com/developer/article/2437213
- https://www.cnblogs.com/LeouMaster/p/18212929
- https://ddpoc.com/DVB-2025-8848.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/141123460
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/GeoServer/GeoServer%E7%B3%BB%E7%BB%9Fwms%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://get-shell.com/4040.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202407/t20240704_103927.html
- http://www.bmth666.cn/2025/04/07/CVE-2024-36401-GeoServer-RCE%E5%AE%9E%E6%88%98%E5%88%A9%E7%94%A8/index.html
- https://www.cnblogs.com/x3cc/p/19081102
- https://cloud.tencent.com/developer/article/2435923
- https://www.seczone.cn/news/453.html
- https://chinese.opswat.com/blog/cve-2024-36401-in-open-source-geoserver-exposes-systems-to-remote-code-execution
- https://cn-sec.com/archives/2937453.html
- https://www.sohu.com/a/791580568_786896
- https://blog.certcube.com/geoserver-remote-code-execution-cve-2024-36401/
- https://www.hnitns.com/index.php?id=258
- https://blog.csdn.net/bring_coco/article/details/143804097
- https://xsx.tw/hack/3702/
- https://blog.51cto.com/u_15891519/11384413
- https://geoserver.org/vulnerability/2024/09/12/cve-2024-36401.html
- https://github.com/Mr-xn/CVE-2024-36401
- https://www.sonicwall.com/blog/geoserver-rce-vulnerability-cve-2024-36401-being-exploited-in-the-wild
- https://www.keysight.com/blogs/en/tech/nwvs/2024/09/03/cve-2024-36401-rce-in-geoserver
- https://nvd.nist.gov/vuln/detail/cve-2024-36401
