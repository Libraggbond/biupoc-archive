---
title: Microsoft SharePoint 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: microsoft
product: Microsoft SharePoint
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NHVzN83VJ92I2qRz5FsR0ySds7CfrcTMM8HnobCuS1ZRsYKh6lQaPTkoeqaEaCd18AlduIBHGTIWEPkV_YpJoQHs
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-02967
- https://avd.aliyun.com/detail?id=AVD-2020-1454
- https://cloud.tencent.com/developer/article/1799009
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-32097
- https://support.microsoft.com/zh-cn/topic/sharepoint-enterprise-server-2016-%E7%9A%84%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E8%AF%B4%E6%98%8E-4%E6%9C%8814%E6%97%A5-2020-f624b4a9-9caa-1ce9-2443-46acbefc505e
- https://nvd.nist.gov/vuln/detail/cve-2020-1573
- https://www.sentinelone.com/vulnerability-database/cve-2026-20945/
- https://support.microsoft.com/en-us/topic/description-of-the-security-update-for-sharepoint-server-2019-february-11-2020-eee7c0a1-f7a4-530f-6ede-67ef1bd10739
- https://www.microsoft.com/en-us/msrc/blog/2010/04/sharepoint-xss-issue
- https://avd.aliyun.com/detail?id=AVD-2020-1456
---

# Microsoft SharePoint 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NHVzN83VJ92I2qRz5FsR0ySds7CfrcTMM8HnobCuS1ZRsYKh6lQaPTkoeqaEaCd18AlduIBHGTIWEPkV_YpJoQHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft SharePoint是美国微软（Microsoft）公司的一套企业业务协作平台。该平台用于对业务信息进行整合，并能够共享工作、与他人协同工作、组织项目和工作组、搜索人员和信息。 Microsoft SharePoint存在跨站脚本漏洞。攻击者利用该漏洞执行欺骗攻击。以下产品和版本受到影响：Microsoft SharePoint Enterprise Server 2016,Microsoft SharePoint Server 2019,Microsoft SharePoint Server Subscription Edition。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-02967
- https://avd.aliyun.com/detail?id=AVD-2020-1454
- https://cloud.tencent.com/developer/article/1799009
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-32097
- https://support.microsoft.com/zh-cn/topic/sharepoint-enterprise-server-2016-%E7%9A%84%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E8%AF%B4%E6%98%8E-4%E6%9C%8814%E6%97%A5-2020-f624b4a9-9caa-1ce9-2443-46acbefc505e
- https://nvd.nist.gov/vuln/detail/cve-2020-1573
- https://www.sentinelone.com/vulnerability-database/cve-2026-20945/
- https://support.microsoft.com/en-us/topic/description-of-the-security-update-for-sharepoint-server-2019-february-11-2020-eee7c0a1-f7a4-530f-6ede-67ef1bd10739
- https://www.microsoft.com/en-us/msrc/blog/2010/04/sharepoint-xss-issue
- https://avd.aliyun.com/detail?id=AVD-2020-1456
