---
title: 大华城市安防监控系统平台 attachment_getAttList.action SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华城市安防监控系统平台
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WW_uy8R4rXbdwJu13o9eVJkTfZKYBQ3tIX-s6tVCxHfrqxOL9WwsNh7IYAnjepCz7P1w9Qy0gTbZjqGWP2THNSq8vEMEQZk2lsM-IAV9rimMyjBK4_CgvqjncA9vlS5qEa1u-_Y-VQSYmw_3
references:
- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://github.com/eeeeeeeeee-code/POC
- https://wiki.tntsec.com/docs/bug/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/attachment/page/3
- https://github.com/yujiangxian/pocwiki
- https://zhuanlan.zhihu.com/p/4249525215
- https://blog.csdn.net/weixin_43567873/article/month/2024/03/04
- https://blog.csdn.net/m0_71784624/article/details/142259813
- https://cloud.tencent.cn/developer/article/2430509
- https://xxhglzx.ayit.edu.cn/info/1019/1261.htm
- https://www.cnblogs.com/pursue-security/p/17738749.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
---

# 大华城市安防监控系统平台 attachment_getAttList.action SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WW_uy8R4rXbdwJu13o9eVJkTfZKYBQ3tIX-s6tVCxHfrqxOL9WwsNh7IYAnjepCz7P1w9Qy0gTbZjqGWP2THNSq8vEMEQZk2lsM-IAV9rimMyjBK4_CgvqjncA9vlS5qEa1u-_Y-VQSYmw_3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华城市安防监控系统平台
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://github.com/eeeeeeeeee-code/POC
- https://wiki.tntsec.com/docs/bug/iot/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8readpic%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/attachment/page/3
- https://github.com/yujiangxian/pocwiki
- https://zhuanlan.zhihu.com/p/4249525215
- https://blog.csdn.net/weixin_43567873/article/month/2024/03/04
- https://blog.csdn.net/m0_71784624/article/details/142259813
- https://cloud.tencent.cn/developer/article/2430509
- https://xxhglzx.ayit.edu.cn/info/1019/1261.htm
- https://www.cnblogs.com/pursue-security/p/17738749.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E7%B3%BB%E7%BB%9F%E5%B9%B3%E5%8F%B0%E7%AE%A1%E7%90%86%E5%AD%98%E5%9C%A8user_edit.action%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
