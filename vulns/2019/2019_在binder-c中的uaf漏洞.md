---
title: 在binder.c中的UAF漏洞
cve: ''
severity: 高危
type: 内存释放后再次引用
vendor: ''
product: android
published: '2019-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e2Ok8jZE5szqhSM3ZlAf-6DFan4hTsdRLGChIo3IaW6DhFwuY04tWWors-Qp8cfCWJRH
references:
- https://bbs.kanxue.com/thread-266198.htm
- https://zhuanlan.zhihu.com/p/357867006
- https://www.4hou.com/posts/B1VJ
- https://www.huawei.com/cn/psirt/security-advisories/2019/huawei-sa-20191030-01-binder-cn
- https://geneblue.github.io/2019/10/23/android/vul--android-binder-cve20192215/
- https://blog.csdn.net/weixin_28679635/article/details/117669204
- https://www.exploit-db.com/exploits/47463
- https://avd.aliyun.com/detail?id=AVD-2026-23184
- https://nvd.nist.gov/vuln/detail/CVE-2024-46740
- https://www.longterm.io/cve-2020-0423.html
---

# 在binder.c中的UAF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e2Ok8jZE5szqhSM3ZlAf-6DFan4hTsdRLGChIo3IaW6DhFwuY04tWWors-Qp8cfCWJRH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：内存释放后再次引用
- **影响产品**：android
- **收录日期**：2019-10-12
- **PoC 状态**：Not yet public

## 描述

在binder.c中的UAF漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.kanxue.com/thread-266198.htm
- https://zhuanlan.zhihu.com/p/357867006
- https://www.4hou.com/posts/B1VJ
- https://www.huawei.com/cn/psirt/security-advisories/2019/huawei-sa-20191030-01-binder-cn
- https://geneblue.github.io/2019/10/23/android/vul--android-binder-cve20192215/
- https://blog.csdn.net/weixin_28679635/article/details/117669204
- https://www.exploit-db.com/exploits/47463
- https://avd.aliyun.com/detail?id=AVD-2026-23184
- https://nvd.nist.gov/vuln/detail/CVE-2024-46740
- https://www.longterm.io/cve-2020-0423.html
