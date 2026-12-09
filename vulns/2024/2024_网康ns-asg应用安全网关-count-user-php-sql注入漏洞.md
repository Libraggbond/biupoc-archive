---
title: 网康NS-ASG应用安全网关 count_user.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 网康
product: 网康NS-ASG应用安全网关
published: '2024-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f4yiPnFybfSsdvdIYuXN-yINhlJZuvkG8iXcnt_RcorKD9Ff30r-VT7mgLLe_sUa6FR0-3INMGJJEaxjcUAc5qybjTBUC5OvZjLuRUGAy7SZPhDhSWH87A
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-058987
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=480
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80NS-ASG%E5%BA%94%E7%94%A8%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3config_Anticrack.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-6903
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5960
- https://cloud.tencent.com/developer/article/2396487
- https://blog.csdn.net/qq_39342001/article/details/136779572
- https://qkl.seebug.org/vuldb/ssvid-90750
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80/%E7%BD%91%E5%BA%B7NS-ASG%E5%BA%94%E7%94%A8%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3singlelogin.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 网康NS-ASG应用安全网关 count_user.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f4yiPnFybfSsdvdIYuXN-yINhlJZuvkG8iXcnt_RcorKD9Ff30r-VT7mgLLe_sUa6FR0-3INMGJJEaxjcUAc5qybjTBUC5OvZjLuRUGAy7SZPhDhSWH87A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：网康NS-ASG应用安全网关
- **收录日期**：2024-11-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-058987
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=480
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80NS-ASG%E5%BA%94%E7%94%A8%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3config_Anticrack.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-6903
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5960
- https://cloud.tencent.com/developer/article/2396487
- https://blog.csdn.net/qq_39342001/article/details/136779572
- https://qkl.seebug.org/vuldb/ssvid-90750
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E5%BA%B7%E7%A7%91%E6%8A%80/%E7%BD%91%E5%BA%B7NS-ASG%E5%BA%94%E7%94%A8%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3singlelogin.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
