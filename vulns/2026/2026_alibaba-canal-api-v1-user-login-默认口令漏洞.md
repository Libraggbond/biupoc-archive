---
title: Alibaba Canal /api/v1/user/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: 阿里云
product: Alibaba Canal
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IXaEFaz2K4m5QE2U0oq-mYmJzae0aguP0ucQ4hfyeKbbADijUMBe43v0X32ofHnoREb1n_5_DdvwDgZi8OtZgBqOK5SoRHxqoSHKfUqS
references:
- https://avd.aliyun.com/detail?id=AVD-02021-0029
- https://github.com/alibaba/canal/issues/2140
- https://www.cnblogs.com/konf/p/15014481.html
- https://www.o2oxy.cn/3052.html
- https://github.com/hktalent/MyDocs/blob/main/Alibaba-Canal-config-%E4%BA%91%E5%AF%86%E9%92%A5%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
---

# Alibaba Canal /api/v1/user/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IXaEFaz2K4m5QE2U0oq-mYmJzae0aguP0ucQ4hfyeKbbADijUMBe43v0X32ofHnoREb1n_5_DdvwDgZi8OtZgBqOK5SoRHxqoSHKfUqS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Alibaba Canal
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Alibaba Canal是阿里巴巴集团开源的MySQL增量数据订阅&amp;消费组件，主要用于MySQL的增量数据解析和同步，广泛应用于数据同步、数据缓存、数据异构等场景。Alibaba Canal存在默认口令漏洞，系统预设管理员账户 admin/123456，攻击者可直接利用这些凭据登录系统获取完整的管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-02021-0029
- https://github.com/alibaba/canal/issues/2140
- https://www.cnblogs.com/konf/p/15014481.html
- https://www.o2oxy.cn/3052.html
- https://github.com/hktalent/MyDocs/blob/main/Alibaba-Canal-config-%E4%BA%91%E5%AF%86%E9%92%A5%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
