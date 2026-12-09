---
title: 用友 U8 Cloud ClientRequestDispatch 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友U8 Cloud
published: '2024-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-nlUTCUoNMXK6kMIuMj-pQKmu1Rqe34FbhCxrQvMl0YOMfsEbhNz3L1hHMDjdcFfY7ka847zd59NjyRjYZo32FiPAAXEc2SkC2J-k0cmB-s
references:
- https://comate.baidu.com/zh/page/s0y5eivjdua
- https://www.ddpoc.com/DVB-2024-7644.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3ServiceDispatcherServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqp1rup0lnec5jjugao0
- https://www.cnblogs.com/cwkiller/p/19030876
- https://www.secrss.com/articles/59025?app=1
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/657862058
- https://blog.csdn.net/weixin_43567873/article/details/138276664
- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
- https://stack.chaitin.com/vuldb/detail/ff7df135-8a40-4bd9-87e2-bf586bdf90c1
- https://cn-sec.com/archives/2272368.html
- https://github.com/qi4L/yongyouScan-go
- https://cn-sec.com/archives/tag/clientrequestdis
---

# 用友 U8 Cloud ClientRequestDispatch 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-nlUTCUoNMXK6kMIuMj-pQKmu1Rqe34FbhCxrQvMl0YOMfsEbhNz3L1hHMDjdcFfY7ka847zd59NjyRjYZo32FiPAAXEc2SkC2J-k0cmB-s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-04-24
- **PoC 状态**：Not yet public

## 描述

用友 U8 Cloud ClientRequestDispatch 接口存在反序列化漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://comate.baidu.com/zh/page/s0y5eivjdua
- https://www.ddpoc.com/DVB-2024-7644.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3ServiceDispatcherServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqp1rup0lnec5jjugao0
- https://www.cnblogs.com/cwkiller/p/19030876
- https://www.secrss.com/articles/59025?app=1
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/657862058
- https://blog.csdn.net/weixin_43567873/article/details/138276664
- https://www.h3c.com/cn/d_202310/1949410_30003_0.htm
- https://stack.chaitin.com/vuldb/detail/ff7df135-8a40-4bd9-87e2-bf586bdf90c1
- https://cn-sec.com/archives/2272368.html
- https://github.com/qi4L/yongyouScan-go
- https://cn-sec.com/archives/tag/clientrequestdis
