---
title: 蓝凌 OA /sys/ui/extend/varkind/custom.jsp XMLDecoder 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,两高一弱,AI
vendor: 蓝凌
product: 蓝凌OA
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uSAXASrI_rQ7jIhmGJDXKYIj32aiIYvGy4n2njPY8rtvpmiSoGQ2jaPSzXhAizuxWHT01Dn75h5yI67xvtnKukKOygUxoyLpK27bpmIqQg9UtAUoLQ8zmHfSefh84kCKjjM
references:
- https://jiushill.github.io/posts/980cff8b.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2304658
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://bbs.decoyit.com/thread-588-1-1.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20%E5%89%8D%E5%8F%B0%20SSRF%20%E5%88%B0%20RCE.md
- https://blog.csdn.net/qq_33608000/article/details/136564066
- https://www.hackjie.com/docs/3288.html
- https://zhuanlan.zhihu.com/p/372388563
- https://www.cnblogs.com/cn-gov/p/14961849.html
- https://developer.aliyun.com/article/1159812
- https://www.modb.pro/db/154138
- https://cn-sec.com/archives/2437218.html
- https://developer.volcengine.com/articles/7381543614968496138
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://cloud.tencent.com/developer/article/1937701
- https://www.cnblogs.com/pandana/p/14779233.html
---

# 蓝凌 OA /sys/ui/extend/varkind/custom.jsp XMLDecoder 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uSAXASrI_rQ7jIhmGJDXKYIj32aiIYvGy4n2njPY8rtvpmiSoGQ2jaPSzXhAizuxWHT01Dn75h5yI67xvtnKukKOygUxoyLpK27bpmIqQg9UtAUoLQ8zmHfSefh84kCKjjM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,两高一弱,AI
- **影响产品**：蓝凌OA
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

蓝凌OA是一款由深圳市蓝凌软件股份有限公司自主研发的全程在线数字化OA系统，广泛应用于大中型企业的在线化办公。该漏洞存在于蓝凌OA的/sys/ui/extend/varkind/custom.jsp接口中，攻击者可以通过发送特制的XML数据，利用反序列化漏洞执行任意命令，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://jiushill.github.io/posts/980cff8b.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20custom.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2304658
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://bbs.decoyit.com/thread-588-1-1.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E8%93%9D%E5%87%8COA%20%E5%89%8D%E5%8F%B0%20SSRF%20%E5%88%B0%20RCE.md
- https://blog.csdn.net/qq_33608000/article/details/136564066
- https://www.hackjie.com/docs/3288.html
- https://zhuanlan.zhihu.com/p/372388563
- https://www.cnblogs.com/cn-gov/p/14961849.html
- https://developer.aliyun.com/article/1159812
- https://www.modb.pro/db/154138
- https://cn-sec.com/archives/2437218.html
- https://developer.volcengine.com/articles/7381543614968496138
- https://zeroday.hitcon.org/vulnerability/ZD-2022-00469
- https://cloud.tencent.com/developer/article/1937701
- https://www.cnblogs.com/pandana/p/14779233.html
