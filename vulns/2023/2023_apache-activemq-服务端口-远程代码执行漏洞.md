---
title: Apache ActiveMQ 服务端口 远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: apache
product: EMQ
published: '2023-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xX4OgwiwQZQIlJR4PyM9wuy05cD08Tdmti6uCzrrvewlgJSDKLcMT_xMc7O5Y9-Ri9UyRNnVR0SP6JU1SaAI6BG7h7WWeB3lnIcd64QCMjg
references:
- https://blog.csdn.net/qq_61872115/article/details/138211697
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-ActiveMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-46604.md
- https://stack.chaitin.com/vuldb/detail/d3db572b-da11-4ac1-a3de-7f5641c50e13
- https://www.cnblogs.com/hetianlab/p/17954024
- https://zhuanlan.zhihu.com/p/663736197
- https://www.h3c.com/cn/d_202312/1978849_30003_0.htm
- https://www.secrss.com/articles/60057
- https://www.huaweicloud.com/notice/2022/20231026103245144.html
- https://avd.aliyun.com/detail?id=AVD-2023-1687513
- https://www.ctfiot.com/141159.html
- https://get-shell.com/99.html
- https://blog.nsfocus.net/apache-activemq/
- http://xxhc.yzu.edu.cn/info/1096/9922.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-ActiveMQ-OpenWire-%E5%8D%8F%E8%AE%AE%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-46604.md
- https://www.venustech.com.cn/new_type/aqtg/20231103/26506.html
- https://zhuanlan.zhihu.com/p/663884082
- https://cloud.tencent.com/developer/article/2569389
- https://www.cnblogs.com/congyou/p/19006537
- https://rivers.chaitin.cn/blog/cq94t2p0lnechd2447s0
- https://github.com/K4ptor/Apache-ActiveMQ-RCE
---

# Apache ActiveMQ 服务端口 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xX4OgwiwQZQIlJR4PyM9wuy05cD08Tdmti6uCzrrvewlgJSDKLcMT_xMc7O5Y9-Ri9UyRNnVR0SP6JU1SaAI6BG7h7WWeB3lnIcd64QCMjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：EMQ
- **收录日期**：2023-08-30
- **PoC 状态**：Not yet public

## 描述

在Apache ActiveMQ 默认安装开放的服务端口，存在未对传入数据进行过滤的方法，进而可以构造数据实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_61872115/article/details/138211697
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-ActiveMQ-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-46604.md
- https://stack.chaitin.com/vuldb/detail/d3db572b-da11-4ac1-a3de-7f5641c50e13
- https://www.cnblogs.com/hetianlab/p/17954024
- https://zhuanlan.zhihu.com/p/663736197
- https://www.h3c.com/cn/d_202312/1978849_30003_0.htm
- https://www.secrss.com/articles/60057
- https://www.huaweicloud.com/notice/2022/20231026103245144.html
- https://avd.aliyun.com/detail?id=AVD-2023-1687513
- https://www.ctfiot.com/141159.html
- https://get-shell.com/99.html
- https://blog.nsfocus.net/apache-activemq/
- http://xxhc.yzu.edu.cn/info/1096/9922.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-ActiveMQ-OpenWire-%E5%8D%8F%E8%AE%AE%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-46604.md
- https://www.venustech.com.cn/new_type/aqtg/20231103/26506.html
- https://zhuanlan.zhihu.com/p/663884082
- https://cloud.tencent.com/developer/article/2569389
- https://www.cnblogs.com/congyou/p/19006537
- https://rivers.chaitin.cn/blog/cq94t2p0lnechd2447s0
- https://github.com/K4ptor/Apache-ActiveMQ-RCE
