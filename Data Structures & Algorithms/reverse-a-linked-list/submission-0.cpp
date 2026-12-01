/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:

    ListNode* dfs(ListNode* cur, ListNode* prev) {
        if(cur == nullptr) {
            return nullptr;
        }
        ListNode* nx = new ListNode(cur->val, prev);
        if(cur->next == nullptr) {
            return nx;
        } else {
            return dfs(cur->next, nx);
        }
    }

    ListNode* reverseList(ListNode* head) {
        return dfs(head, nullptr);
    }
};
