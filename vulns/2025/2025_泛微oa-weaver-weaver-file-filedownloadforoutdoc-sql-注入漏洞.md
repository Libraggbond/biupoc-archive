---
title: 泛微OA /weaver/weaver.file.FileDownloadForOutDoc SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 泛微
product: 泛微OA
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dI7YsnSAHZae515yGvfS63tw3JfblNmQELqAOj0N2SScx2FFwsxNP82TbFjacxYO2pnjcFQtthBi7UY-hVRIQ3gt24uv2tMjVGeUX6LJFdY6HSGLB60
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677238.html
- https://zhuanlan.zhihu.com/p/643485663
- https://stack.chaitin.com/vuldb/detail/53b83df2-32c0-4152-a7d9-3da5b80118d7
- https://cn-sec.com/archives/1879780.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://www.secrss.com/articles/56489
- https://cn-sec.com/archives/1871850.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7896
- https://www.weaver.com.cn/cs/securityDownload.asp#
---

# 泛微OA /weaver/weaver.file.FileDownloadForOutDoc SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dI7YsnSAHZae515yGvfS63tw3JfblNmQELqAOj0N2SScx2FFwsxNP82TbFjacxYO2pnjcFQtthBi7UY-hVRIQ3gt24uv2tMjVGeUX6LJFdY6HSGLB60) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：泛微OA
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

泛微OA系统在/weaver/weaver.file.FileDownloadForOutDoc接口中存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，未经授权地访问数据库中的敏感信息，可能导致数据泄露、篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-e-cology-FileDownloadForOutDoc%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677238.html
- https://zhuanlan.zhihu.com/p/643485663
- https://stack.chaitin.com/vuldb/detail/53b83df2-32c0-4152-a7d9-3da5b80118d7
- https://cn-sec.com/archives/1879780.html
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://www.secrss.com/articles/56489
- https://cn-sec.com/archives/1871850.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7896
- https://www.weaver.com.cn/cs/securityDownload.asp#
