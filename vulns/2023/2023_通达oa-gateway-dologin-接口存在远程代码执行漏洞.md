---
title: 通达OA /gateway/dologin 接口存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 通达
product: 通达OA
published: '2023-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3_UN7XJDvt_sWTvf48suNyDw8T_NLw_Fo-QUdfGVNkUjriWltkQ83wzoF8OcSm3b6d4KMza51_qNckLHNwPl-yVR1gzqZDmKCwk4cqlwMlZ5Ja6JvEds-iA
references:
- https://www.ddpoc.com/DVB-2025-9097.html
- https://www.anquanke.com/post/id/201174
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E9%80%9A%E8%BE%BEOA.md
- https://cloud.tencent.com/developer/article/2288066
- https://www.huaweicloud.com/notice/2018/20200819233645120.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%2011.6%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://wxb.fzu.edu.cn/info/1015/1700.htm
- https://qiita.com/shimizukawasaki/items/8f801193b9ffc6e04d2d
- https://stack.chaitin.com/vuldb/detail/8330e92c-d4fd-4d8e-8b79-b03b19f77454
- https://cert.360.cn/warning/detail?id=33cdea70fb8b9ac5d608333f73e85fbe
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.8-getway.php-%E8%BF%9C%E7%A8%8B%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB%E6%BC%8F%E6%B4%9E.md
- https://download.xray.cool/vul/453vul.pdf
- https://cloud.tencent.com/developer/article/1602321
- https://www.cnblogs.com/wangfuguiblog/p/13712433.html
- https://blog.csdn.net/weixin_42918771/article/details/107181376
- https://www.cnblogs.com/lidaye1928/p/12527757.html
---

# 通达OA /gateway/dologin 接口存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3_UN7XJDvt_sWTvf48suNyDw8T_NLw_Fo-QUdfGVNkUjriWltkQ83wzoF8OcSm3b6d4KMza51_qNckLHNwPl-yVR1gzqZDmKCwk4cqlwMlZ5Ja6JvEds-iA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：通达OA
- **收录日期**：2023-08-02
- **PoC 状态**：Not yet public

## 描述

通达OA 11.9 SP7 dologin远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9097.html
- https://www.anquanke.com/post/id/201174
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E9%80%9A%E8%BE%BEOA.md
- https://cloud.tencent.com/developer/article/2288066
- https://www.huaweicloud.com/notice/2018/20200819233645120.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%2011.6%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://wxb.fzu.edu.cn/info/1015/1700.htm
- https://qiita.com/shimizukawasaki/items/8f801193b9ffc6e04d2d
- https://stack.chaitin.com/vuldb/detail/8330e92c-d4fd-4d8e-8b79-b03b19f77454
- https://cert.360.cn/warning/detail?id=33cdea70fb8b9ac5d608333f73e85fbe
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.8-getway.php-%E8%BF%9C%E7%A8%8B%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB%E6%BC%8F%E6%B4%9E.md
- https://download.xray.cool/vul/453vul.pdf
- https://cloud.tencent.com/developer/article/1602321
- https://www.cnblogs.com/wangfuguiblog/p/13712433.html
- https://blog.csdn.net/weixin_42918771/article/details/107181376
- https://www.cnblogs.com/lidaye1928/p/12527757.html
