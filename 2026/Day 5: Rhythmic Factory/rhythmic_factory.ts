import { readFileSync } from "node:fs";

function getOperations(inputPath: string): string[] {
    const input = readFileSync(inputPath, "utf8");
    const operations = input.trim().split(' ').map((operation: string) => operation.slice(1, -1));
    return operations;
}

function applyOperation(digits: number[], operation: string): number[] {
    if (operation.length === 1) {      // [A]
        if (digits[0] === 0) {
            digits[0] = Number(operation);
        } else {
            digits.push(Number(operation));
        }
    } else if (operation[0] === '*') { // [*A]
        const total = Number(digits.join('')) * Number(operation[1]);
        digits = String(total).split('').map(Number);
    } else if (operation[0] === '/') { // [/A]
        const total = Math.floor(Number(digits.join('')) / Number(operation[1]));
        digits = String(total).split('').map(Number);
    } else if (operation[1] === '-') { // [A->B]]
        let a = Number(operation[0]);
        let b = Number(operation[3]);
        digits = digits.map(digit => digit === a ? b : digit);
    } else if (operation === "oct") {  // [oct]
        const octal = (Number(digits.join(''))).toString(8);
        digits = String(octal).split('').map(Number);
    } else {    // [bksp]
        if (digits.length === 1) {
            digits[0] = 0;
        } else if (digits.length >= 1) {
            digits.pop();
        }
    }

    return digits;
}

// Part 1
function backtrack(digits: number[], operations: string[], presses: number, reachable: Set<number>): void {
    reachable.add(Number(digits.join('')));

    // Base case
    if (presses === 3) {
        return;
    }

    // Explore operations recursively
    for (const op of operations) {
        const nextDigits = applyOperation([...digits], op);
        backtrack(nextDigits, operations, presses + 1, reachable);
    }
}

function backtrackUnlimited(digits: number[], operations: string[], reachable: Set<number>): void {
    if (digits.length > 4) {
        return;
    }

    let total = Number(digits.join(''))
    if (reachable.has(total)) {
        return;
    }

    reachable.add(total);

    // Explore operations recursively
    for (const op of operations) {
        const nextDigits = applyOperation([...digits], op);
        backtrackUnlimited(nextDigits, operations, reachable);
    }
}

function countReachableNumbers(operations: string[], normal: boolean = true): number {
    const reachable = new Set<number>();

    normal ? backtrack([0], operations, 0, reachable) : backtrackUnlimited([0], operations, reachable);

    return [...reachable].reduce((sum, num) => sum += num, 0);
}

function main(): void {
    const operations = getOperations("input.txt");

    console.log(countReachableNumbers(operations));

    console.log(countReachableNumbers(operations, false));
}

main();
