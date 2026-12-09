---
title: 用友U8 Cloud系统 smartweb2 SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 用友
product: 用友U8 Cloud
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2d_K7LqSFfm_RHNEKD6F_-NLdesqpYNQuMIrjtSR6iv2v9h9JS7olfVAkpL2cxl8VRcijOj1hDavqlBjnsOBc4jQcnJhV_UXmA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://blog.csdn.net/qq_36618918/article/details/135415299
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://github.com/novysodope/fupo_for_yonyou
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8%20cloud%E5%AD%98%E5%9C%A8RegisterServlet%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bu8
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://wiki.shikangsi.com/list/wiki/?page=55
- https://github.com/zan8in/wy876-POC
- https://cloud.tencent.com/developer/article/2416087
---

# 用友U8 Cloud系统 smartweb2 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2d_K7LqSFfm_RHNEKD6F_-NLdesqpYNQuMIrjtSR6iv2v9h9JS7olfVAkpL2cxl8VRcijOj1hDavqlBjnsOBc4jQcnJhV_UXmA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud系统中存在SQL注入漏洞，此漏洞是由于未充分验证用户输入smartweb2的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://blog.csdn.net/qq_36618918/article/details/135415299
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://github.com/novysodope/fupo_for_yonyou
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8%20cloud%E5%AD%98%E5%9C%A8RegisterServlet%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bu8
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://wiki.shikangsi.com/list/wiki/?page=55
- https://github.com/zan8in/wy876-POC
- https://cloud.tencent.com/developer/article/2416087
