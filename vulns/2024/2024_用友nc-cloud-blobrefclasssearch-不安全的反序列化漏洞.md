---
title: 用友NC-Cloud blobRefClassSearch 不安全的反序列化漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 用友
product: 用友NC
published: '2024-07-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JvKfzfNi3ZV9nAJj0WqJx6RvTLQe4vdiJDR2X2BQGJEn9K_QcGrx3b91tehAZQMYbV5PCkBtkOB491nJrjNoKqUfXeKvzDhB4ByHNEeJC13UxNwIwsQGZqz9-g
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E6%8E%A5%E5%8F%A3blobRefClassSearch%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3007226.html
- https://www.secevery.com/toBugInfo?id=1813153539837566978
- https://www.ddpoc.com/DVB-2024-7463.html
- http://nccloud.yytimes.com/q_973.html
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BNC%20Cloud%E5%AD%98%E5%9C%A8blobRefClassSearch%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/novysodope/fupo_for_yonyou
- https://blog.csdn.net/weixin_39605894/article/details/111633064
---

# 用友NC-Cloud blobRefClassSearch 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JvKfzfNi3ZV9nAJj0WqJx6RvTLQe4vdiJDR2X2BQGJEn9K_QcGrx3b91tehAZQMYbV5PCkBtkOB491nJrjNoKqUfXeKvzDhB4ByHNEeJC13UxNwIwsQGZqz9-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：用友NC
- **收录日期**：2024-07-13
- **PoC 状态**：Not yet public

## 描述

用友NC-Cloud存在不安全的反序列化漏洞。该漏洞是由于接口 blobRefClassSearch 对需要反序列化的数据没有经过充分验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E6%8E%A5%E5%8F%A3blobRefClassSearch%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3007226.html
- https://www.secevery.com/toBugInfo?id=1813153539837566978
- https://www.ddpoc.com/DVB-2024-7463.html
- http://nccloud.yytimes.com/q_973.html
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BNC%20Cloud%E5%AD%98%E5%9C%A8blobRefClassSearch%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/novysodope/fupo_for_yonyou
- https://blog.csdn.net/weixin_39605894/article/details/111633064
