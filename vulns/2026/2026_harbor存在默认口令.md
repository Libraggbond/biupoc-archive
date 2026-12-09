---
title: Harbor存在默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: linuxfoundation
product: Harbor
published: '2026-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_PgMZpR-MjC1gLuNZ7uCPtLpz1vK66wzVWgNLkP-uGEW64X1YhXYoLdRf5cQbUyNBSQ8
references:
- https://blog.csdn.net/lingdu_789/article/details/116889968
- https://comate.baidu.com/zh/page/v1ovvmux9gm
- https://goharbor.io/docs/2.0.0/install-config/configure-yml-file/
- https://goharbor.io/docs/1.10/install-config/run-installer-script/
- https://www.cnblogs.com/linanjie/p/13912017.html
- https://cloud.tencent.com/developer/article/2034450
- https://github.com/goharbor/harbor-helm/issues/589
- https://blog.csdn.net/redis7keeper/article/details/154230896
- https://juejin.cn/post/7135068897425752101
- https://www.jermey.cn/2020/11/30/1.html
---

# Harbor存在默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_PgMZpR-MjC1gLuNZ7uCPtLpz1vK66wzVWgNLkP-uGEW64X1YhXYoLdRf5cQbUyNBSQ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Harbor
- **收录日期**：2026-03-24
- **PoC 状态**：Not yet public

## 描述

Harbor存在默认口令，攻击者可以直接登录后台进行敏感操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/lingdu_789/article/details/116889968
- https://comate.baidu.com/zh/page/v1ovvmux9gm
- https://goharbor.io/docs/2.0.0/install-config/configure-yml-file/
- https://goharbor.io/docs/1.10/install-config/run-installer-script/
- https://www.cnblogs.com/linanjie/p/13912017.html
- https://cloud.tencent.com/developer/article/2034450
- https://github.com/goharbor/harbor-helm/issues/589
- https://blog.csdn.net/redis7keeper/article/details/154230896
- https://juejin.cn/post/7135068897425752101
- https://www.jermey.cn/2020/11/30/1.html
