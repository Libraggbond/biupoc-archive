---
title: Microsoft Internet Explorer JScript9 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wySx3SdRWXRWywKVAVu-4oFBvqaPxG_FUVTPiBxrJ79FwRwayaZTg6iFWZmeWM5CUW_U-7-xSUtjOipsn6uovcmIIcImZt3Bteyhw6plnSVV1B3enoaWIw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-1380
- https://www.sentinelone.com/vulnerability-database/CVE-2020-0674/
- https://www.cnblogs.com/bflw/p/13297970.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/107314947
- https://ti.qianxin.com/advisory/articles/update-microsoft-ie-jscript-remote-command-execution-0day-vulnerability-cve-2020-0674-notice/
- https://www.secrss.com/articles/17750
- https://ccb.belgium.be/advisories/internet-explorer-remote-code-execution-vulnerability-0
- https://avd.aliyun.com/detail?id=AVD-2020-1380
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-1380
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-065
---

# Microsoft Internet Explorer JScript9 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wySx3SdRWXRWywKVAVu-4oFBvqaPxG_FUVTPiBxrJ79FwRwayaZTg6iFWZmeWM5CUW_U-7-xSUtjOipsn6uovcmIIcImZt3Bteyhw6plnSVV1B3enoaWIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 9版本中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可通过访问被删除的对象，执行任意代码。也称“JScript9 远程代码执行漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-1380
- https://www.sentinelone.com/vulnerability-database/CVE-2020-0674/
- https://www.cnblogs.com/bflw/p/13297970.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/107314947
- https://ti.qianxin.com/advisory/articles/update-microsoft-ie-jscript-remote-command-execution-0day-vulnerability-cve-2020-0674-notice/
- https://www.secrss.com/articles/17750
- https://ccb.belgium.be/advisories/internet-explorer-remote-code-execution-vulnerability-0
- https://avd.aliyun.com/detail?id=AVD-2020-1380
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-1380
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-065
