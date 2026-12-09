---
title: 致远互联FE addUser.jsp 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 致远
product: 致远互联FE
published: '2025-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VOQlqF6IhFYYMoA2JIf_S2qs84bv9EvzPeVFJwPV_QNEmObaFf5SYlCAMzpJf61gn2XjNCTCTk7WjlI3V7ZUzC5juPTtRvwH0X1G
references:
- https://www.ddpoc.com/DVB-2025-8942.html
- https://cn-sec.com/archives/4073033.html
- https://cve.imfht.com/detail/CVE-2025-2030
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0codeMoreWidget.js%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443509
- https://adg.csdn.net/696f4c3f437a6b403369ee60.html
---

# 致远互联FE addUser.jsp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VOQlqF6IhFYYMoA2JIf_S2qs84bv9EvzPeVFJwPV_QNEmObaFf5SYlCAMzpJf61gn2XjNCTCTk7WjlI3V7ZUzC5juPTtRvwH0X1G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：致远互联FE
- **收录日期**：2025-03-10
- **PoC 状态**：Not yet public

## 描述

致远互联FE是一款专注于协同管理软件领域的数智化运营平台及云服务提供商的系统。致远互联FE 存在SQL注入漏洞，未授权的攻击者可以通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8942.html
- https://cn-sec.com/archives/4073033.html
- https://cve.imfht.com/detail/CVE-2025-2030
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0codeMoreWidget.js%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443509
- https://adg.csdn.net/696f4c3f437a6b403369ee60.html
