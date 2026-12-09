---
title: 泛微e-cology 前台SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微e c ecology
published: '2025-07-09 10:38:06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S-MDokAantalzrEAjMuHtPNY88804yZsqN_CtaiLI_HBQKmxfAR4KUn_gU6i9si22YQT2YG7v2GOuXvgX9g1
references:
- https://github.com/winterwolf32/CVE-S---Penetration_Testing_POC-/blob/master/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://cloud.tencent.com/developer/article/2443506
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3HrmService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://bbs.chaitin.cn/topic/629
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/2566926
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://jx-yanxin.com/h-nd-11.html
- https://wxb.fzu.edu.cn/info/1015/1885.htm
---

# 泛微e-cology 前台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S-MDokAantalzrEAjMuHtPNY88804yZsqN_CtaiLI_HBQKmxfAR4KUn_gU6i9si22YQT2YG7v2GOuXvgX9g1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微e c ecology
- **收录日期**：2025-07-09 10:38:06
- **PoC 状态**：Not yet public

## 描述

2025年7月，泛微官方发布v10.76补丁修复了一处 SQL注入漏洞，经分析，攻击者可利用此漏洞获取服务器敏感信息，如结合其他后台漏洞可导致代码执行，最终造成服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/winterwolf32/CVE-S---Penetration_Testing_POC-/blob/master/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://cloud.tencent.com/developer/article/2443506
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3HrmService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/ffx1/p/12653555.html
- https://bbs.chaitin.cn/topic/629
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AE%20e-cology%20OA%20%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/2566926
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677247.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://jx-yanxin.com/h-nd-11.html
- https://wxb.fzu.edu.cn/info/1015/1885.htm
