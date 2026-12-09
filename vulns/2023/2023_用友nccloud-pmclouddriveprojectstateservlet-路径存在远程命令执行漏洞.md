---
title: 用友NCCloud /PMCloudDriveProjectStateServlet 路径存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2023-12-18 17:46:24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0yDzzYtsl38n1_jD-jGkbKArzDYxkUQqpJD7pfGRnT8xLQH3eT4ooyqOcrYNPPdozj6NRnwniI41m43WsNHI6rJyFNyWQ05GgCzr7PuSDHlHrU-sxscqqS9xJH8IJDykolJKHP6nLJiROBKT
references:
- https://www.cnblogs.com/spmonkey/p/18013576
- https://www.ddpoc.com/DVB-2024-6388.html
- https://zhuanlan.zhihu.com/p/645520783
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://stack.chaitin.com/poc/detail/4609
- https://blog.csdn.net/qq_33608000/article/details/127156674
- https://drea1v1.github.io/2020/06/17/%E7%94%A8%E5%8F%8Bnc%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
---

# 用友NCCloud /PMCloudDriveProjectStateServlet 路径存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0yDzzYtsl38n1_jD-jGkbKArzDYxkUQqpJD7pfGRnT8xLQH3eT4ooyqOcrYNPPdozj6NRnwniI41m43WsNHI6rJyFNyWQ05GgCzr7PuSDHlHrU-sxscqqS9xJH8IJDykolJKHP6nLJiROBKT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2023-12-18 17:46:24
- **PoC 状态**：Not yet public

## 描述

用友-NC-Cloud在/service/~aert/PMCloudDriveProjectStateServlet存在jndi注入，可以远程命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/18013576
- https://www.ddpoc.com/DVB-2024-6388.html
- https://zhuanlan.zhihu.com/p/645520783
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://stack.chaitin.com/poc/detail/4609
- https://blog.csdn.net/qq_33608000/article/details/127156674
- https://drea1v1.github.io/2020/06/17/%E7%94%A8%E5%8F%8Bnc%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
