---
title: 用友NC IBapIOService 接口存在XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-03-20 21:10:16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rau5DjNK5G9gv0KiwW7H1FvfMpK1IADk8p95jf3Pxe37JFpKuETeoMs514GxxiS_sY4lYKMEt2ji9DVuGLzlXK7uNIQymBw
references:
- https://cn-sec.com/archives/2577035.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://www.cnblogs.com/pa0fu/p/18269348
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://github.com/j2ekim/YonyouNC_Tip
- https://www.ddpoc.com/DVB-2024-6202.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2387999.html
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
---

# 用友NC IBapIOService 接口存在XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rau5DjNK5G9gv0KiwW7H1FvfMpK1IADk8p95jf3Pxe37JFpKuETeoMs514GxxiS_sY4lYKMEt2ji9DVuGLzlXK7uNIQymBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-03-20 21:10:16
- **PoC 状态**：Not yet public

## 描述

用友NC nc.itf.bap.service.IBapIOService 存在XXE漏洞，攻击者可构造恶意请求使YonYou NC 请求恶意的XML文档，从而触发XXE，从而可造成敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2577035.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://www.cnblogs.com/pa0fu/p/18269348
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://github.com/j2ekim/YonyouNC_Tip
- https://www.ddpoc.com/DVB-2024-6202.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2387999.html
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
