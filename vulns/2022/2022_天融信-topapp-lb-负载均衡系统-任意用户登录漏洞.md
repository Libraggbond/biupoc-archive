---
title: 天融信 TopApp-LB 负载均衡系统 任意用户登录漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: 天融信
product: TopApp-LB
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nqyUqcGfpEHqAMkzhgqwyLHG5gZfaFtFvVg1D1CMVia4NIs7Ww-IDApwY1ieAWtP19P8ZL3J-k1jTEI6O1TTR5w5ccGy-P4fnq6aB7wGkakICEy99Tp1Bbe1
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%A4%A9%E8%9E%8D%E4%BF%A1-TopApp-LB%E7%B3%BB%E7%BB%9F-%E4%BB%BB%E6%84%8F%E7%99%BB%E9%99%86.md
- https://cn-sec.com/archives/1839489.html
- https://www.cnblogs.com/yuzly/p/13673760.html
- https://blog.csdn.net/weixin_44508748/article/details/109897941
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%A4%A9%E8%9E%8D%E4%BF%A1/%E5%A4%A9%E8%9E%8D%E4%BF%A1TopApp-LB%20%E8%B4%9F%E8%BD%BD%E5%9D%87%E8%A1%A1%E7%B3%BB%E7%BB%9FSql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0116727
---

# 天融信 TopApp-LB 负载均衡系统 任意用户登录漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nqyUqcGfpEHqAMkzhgqwyLHG5gZfaFtFvVg1D1CMVia4NIs7Ww-IDApwY1ieAWtP19P8ZL3J-k1jTEI6O1TTR5w5ccGy-P4fnq6aB7wGkakICEy99Tp1Bbe1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：TopApp-LB
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

天融信低版本LB负载均衡系统存在任意登陆漏洞，可以直接使用特定密码绕过认证直接以管理员权限登陆系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%A4%A9%E8%9E%8D%E4%BF%A1-TopApp-LB%E7%B3%BB%E7%BB%9F-%E4%BB%BB%E6%84%8F%E7%99%BB%E9%99%86.md
- https://cn-sec.com/archives/1839489.html
- https://www.cnblogs.com/yuzly/p/13673760.html
- https://blog.csdn.net/weixin_44508748/article/details/109897941
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%A4%A9%E8%9E%8D%E4%BF%A1/%E5%A4%A9%E8%9E%8D%E4%BF%A1TopApp-LB%20%E8%B4%9F%E8%BD%BD%E5%9D%87%E8%A1%A1%E7%B3%BB%E7%BB%9FSql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0116727
