---
title: RocketMQ / 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: RocketMQ
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZjTfWTp_A-vF3wkNlWKF6JgnlbVKP_XAPVtp4d1m0HLiZvpnoerha-jXCdoFra8aQcB81P8X2HrBIds
references:
- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://stack.chaitin.com/techblog/detail/104
- https://zhuanlan.zhihu.com/p/646614752
- https://www.aqtd.com/nd.jsp?id=4606
- https://avd.aliyun.com/detail?id=AVD-2023-33246
- https://security.zone.ci/aliyun/ali_nonvd/253281.html
- https://juejin.cn/post/7468566313338961960
- https://github.com/y1ong/blog-timeline/issues/34
- https://cloud.tencent.com/developer/article/2470144
- https://zhuanlan.zhihu.com/p/644714481
- https://cn-sec.com/archives/3269754.html
- https://nvd.nist.gov/vuln/detail/cve-2023-33246
- https://www.secrss.com/articles/55208
- https://rocketmq.apache.org/zh/docs/security/01security/
- https://bbs.chaitin.cn/topic/644
- https://www.cnblogs.com/sowler/p/18202406
- https://www.sentinelone.com/vulnerability-database/cve-2023-33246/
- https://github.com/jakabakos/CVE-2023-33246_Apache_RocketMQ_RCE
- https://blog.certcube.com/rocketmq-arbitrary-file-write-cve-2023-37582/
---

# RocketMQ / 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZjTfWTp_A-vF3wkNlWKF6JgnlbVKP_XAPVtp4d1m0HLiZvpnoerha-jXCdoFra8aQcB81P8X2HrBIds) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：RocketMQ
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

Apache RocketMQ是美国 Apache 基金会的一款轻量级的数据处理平台和消息传递引擎。&nbsp;Apache RocketMQ 存在未授权访问后台漏洞，无需认证即可进入管理后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/17767846.html
- https://stack.chaitin.com/techblog/detail/104
- https://zhuanlan.zhihu.com/p/646614752
- https://www.aqtd.com/nd.jsp?id=4606
- https://avd.aliyun.com/detail?id=AVD-2023-33246
- https://security.zone.ci/aliyun/ali_nonvd/253281.html
- https://juejin.cn/post/7468566313338961960
- https://github.com/y1ong/blog-timeline/issues/34
- https://cloud.tencent.com/developer/article/2470144
- https://zhuanlan.zhihu.com/p/644714481
- https://cn-sec.com/archives/3269754.html
- https://nvd.nist.gov/vuln/detail/cve-2023-33246
- https://www.secrss.com/articles/55208
- https://rocketmq.apache.org/zh/docs/security/01security/
- https://bbs.chaitin.cn/topic/644
- https://www.cnblogs.com/sowler/p/18202406
- https://www.sentinelone.com/vulnerability-database/cve-2023-33246/
- https://github.com/jakabakos/CVE-2023-33246_Apache_RocketMQ_RCE
- https://blog.certcube.com/rocketmq-arbitrary-file-write-cve-2023-37582/
