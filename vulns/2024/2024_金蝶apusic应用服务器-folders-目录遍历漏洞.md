---
title: 金蝶Apusic应用服务器 /folders 目录遍历漏洞
cve: ''
severity: 中危
type: 目录遍历
vendor: 金蝶
product: 金蝶Apusic
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r063JIJONAeKDSpzoNr6aqee8epfANy6HNYkiL1gjTpCk_WrdrfzXQ0pilNiOyJuBrlNO5bVyuXpJpBe8PFyZKy30cFYjF6u3zvRtu8rrw3fxg
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8(%E4%B8%AD%E9%97%B4%E4%BB%B6)-server_file-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://apusic.com/view-477-110.html
- https://www.cnblogs.com/wshisboy/p/17817506.html
- https://nic.sdufe.edu.cn/info/1004/1795.htm
- https://net.xju.edu.cn/info/1158/1497.htm
- https://www.secrss.com/articles/62091
- https://blog.csdn.net/luochen2436/article/details/135180402
- https://x.threatbook.com/v5/article?threatInfoID=99185
- https://avd.aliyun.com/detail?id=AVD-2025-1795705
- https://apusic.com/view-477-111.html
---

# 金蝶Apusic应用服务器 /folders 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r063JIJONAeKDSpzoNr6aqee8epfANy6HNYkiL1gjTpCk_WrdrfzXQ0pilNiOyJuBrlNO5bVyuXpJpBe8PFyZKy30cFYjF6u3zvRtu8rrw3fxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：金蝶Apusic
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

金蝶Apusic应用服务器（Apusic Application Server，AAS）是一款标准、安全、高效、集成并具丰富功能的企业级应用服务器软件，全面支持JakartaEE8/9的技术规范，提供满足该规范的Web容器、EJB容器以及WebService容器等，支持Websocket1.1、Servlet4.0、HTTP2.0等最新的技术规范，为企业级应用的便捷开发、灵活部署、可靠运行、高效管控以及快速集成等提供关键支撑。由于金蝶Apusic应用服务器 /admin/protected/selector/server_file/folders 接口没有进行校验和过滤，直接将参数拼接到文件操作中，导致出现目录遍历漏洞，未经身份验证的远程攻击者可通过此漏洞读取系统内部系统文件路径及信息，导致信息泄露，系统处于极不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8(%E4%B8%AD%E9%97%B4%E4%BB%B6)-server_file-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://apusic.com/view-477-110.html
- https://www.cnblogs.com/wshisboy/p/17817506.html
- https://nic.sdufe.edu.cn/info/1004/1795.htm
- https://net.xju.edu.cn/info/1158/1497.htm
- https://www.secrss.com/articles/62091
- https://blog.csdn.net/luochen2436/article/details/135180402
- https://x.threatbook.com/v5/article?threatInfoID=99185
- https://avd.aliyun.com/detail?id=AVD-2025-1795705
- https://apusic.com/view-477-111.html
