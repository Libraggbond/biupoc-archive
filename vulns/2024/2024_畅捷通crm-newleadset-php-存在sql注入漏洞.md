---
title: 畅捷通CRM newleadset.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 畅捷通CRM
published: '2024-08-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mesQiBN3XIkVKvDsKfNgbbCu9JvLW-I-Z0kd1PTZNe2Kh_pJSaqJQJCdialIHGHniTir8RETdQCCD9EpRLoM_d_w_wsudSRw5bCW_w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%95%85%E6%8D%B7%E9%80%9ACRM%E7%B3%BB%E7%BB%9Fnewleadset.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8065.html
- https://cn-sec.com/archives/3108500.html
- https://blog.csdn.net/qq_34780861/article/details/137639415
- https://www.cnblogs.com/0day-li/p/19007070
- https://wiki.shikangsi.com/list/wiki/?page=41
- https://developer.aliyun.com/article/1337151
- https://stack.chaitin.com/techblog/detail/109
- https://zhuanlan.zhihu.com/p/17347588314
---

# 畅捷通CRM newleadset.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mesQiBN3XIkVKvDsKfNgbbCu9JvLW-I-Z0kd1PTZNe2Kh_pJSaqJQJCdialIHGHniTir8RETdQCCD9EpRLoM_d_w_wsudSRw5bCW_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：畅捷通CRM
- **收录日期**：2024-08-24
- **PoC 状态**：Not yet public

## 描述

用友畅捷通CRM是面向小企业全力打造的简单、实用的客户关系管理应用。帮助企业用好自己的客户资源、管好商机跟进过程、引导好业务员跟单行为，促进团队销售能力的提升；通过查询和分析，识别企业的价值客户，融合电话、短信、邮件等工具，实现精准营销；帮助企业实现客户智慧经营。畅捷通CRMnewleadset.php 存在SQL注入漏洞，未经身份验证的远程攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%95%85%E6%8D%B7%E9%80%9ACRM%E7%B3%BB%E7%BB%9Fnewleadset.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8065.html
- https://cn-sec.com/archives/3108500.html
- https://blog.csdn.net/qq_34780861/article/details/137639415
- https://www.cnblogs.com/0day-li/p/19007070
- https://wiki.shikangsi.com/list/wiki/?page=41
- https://developer.aliyun.com/article/1337151
- https://stack.chaitin.com/techblog/detail/109
- https://zhuanlan.zhihu.com/p/17347588314
