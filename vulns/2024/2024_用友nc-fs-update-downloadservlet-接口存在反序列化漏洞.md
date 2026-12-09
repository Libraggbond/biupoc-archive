---
title: 用友NC /fs/update/DownloadServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2024-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/14jGQBsvol9d35VJHY66IpDm2lFRRZpBIzOUDJ8Oqb0KFpDZ0TX78k9pWhPAwpaWVYThVHTa-76i-xeI4-cR_rAWsl2wHR9gtIoyF0whAAQX-BDvN6N9k_945_ix
references:
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://cn-sec.com/archives/2108907.html
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3892894.html
---

# 用友NC /fs/update/DownloadServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/14jGQBsvol9d35VJHY66IpDm2lFRRZpBIzOUDJ8Oqb0KFpDZ0TX78k9pWhPAwpaWVYThVHTa-76i-xeI4-cR_rAWsl2wHR9gtIoyF0whAAQX-BDvN6N9k_945_ix) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2024-04-23
- **PoC 状态**：Not yet public

## 描述

/

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://cn-sec.com/archives/2108907.html
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3892894.html
