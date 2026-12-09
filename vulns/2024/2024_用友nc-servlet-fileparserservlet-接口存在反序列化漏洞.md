---
title: 用友NC /servlet/FileParserServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 永中OFD ePub阅读器
published: '2024-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IgdkgAjpwZONSPbXWNigpSLOc11xTuhPZeB81HTcZG34VJxW1_WNOMJ6Hid4tNGwCLZTV1Q5SO0x1um6sNMy7eH-G7oPYiYhKs0LArAml9JDQMGlUlE
references:
- https://stack.chaitin.com/vuldb/detail/5b30b1cf-24a5-45d8-86a9-b4d17de6910c
- https://www.h3c.com/cn/d_202312/1978823_30003_0.htm
- http://www.nyca.edu.cn/u/cms/szxxzx/file/NCFileParserServlet%20.pdf
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
---

# 用友NC /servlet/FileParserServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IgdkgAjpwZONSPbXWNigpSLOc11xTuhPZeB81HTcZG34VJxW1_WNOMJ6Hid4tNGwCLZTV1Q5SO0x1um6sNMy7eH-G7oPYiYhKs0LArAml9JDQMGlUlE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：永中OFD ePub阅读器
- **收录日期**：2024-04-23
- **PoC 状态**：Not yet public

## 描述

/

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5b30b1cf-24a5-45d8-86a9-b4d17de6910c
- https://www.h3c.com/cn/d_202312/1978823_30003_0.htm
- http://www.nyca.edu.cn/u/cms/szxxzx/file/NCFileParserServlet%20.pdf
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
